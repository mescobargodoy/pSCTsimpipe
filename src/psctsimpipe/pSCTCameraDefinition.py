import pandas as pd
import numpy as np
import importlib.resources

def retrieve_psct_pixel_pos(file):
    """
    Reads SCT camera pixel file
    and returns a pandas data frame
    storing the information per pixel

    Parameters
    ----------
    file : path
        path to camera pixel file
    """

    columns = [
        "component", 
        "pix_num, "
        "pix_type",
        "x",
        "y",
        "module_num",
        "board_num_in_module", 
        "channel_num_n_board", 
        "board_id", 
        "pixel_on",
    ]

    df = pd.read_csv(
        file,
        sep=r'\s+',
        # delim_whitespace=True,
        names=columns, 
        skiprows=1
    )
    return df

def pixels_in_module(file, module_num):
    """
    Return a mask where pixels in module_num
    are true and false otherwise

    Parameters
    ----------
    file : path
        path to camera pixel file
    module_num : int
        camera module number
    """
    data = retrieve_psct_pixel_pos(file)
    return data['module_num']==module_num

def get_psct_central_sector_pixels(include_center_module=False):
    """
    Gets a mask for the pSCT central camera modules

    Parameters
    ----------
    include_center_module : bool, optional
        True if you want to include central module, by default False
    """
    with importlib.resources.open_binary(
        "psctsimpipe.data", 
        "psct_camera_pixel_positions.txt"
        ) as psct_camera_def:

        if include_center_module:
            central_module_numbers = [
                56,57,58,59,60,
                71,72,73,74,75,
                86,87,88,89,90,
                101,102,103,104,105,
                116,117,118,119,120
            ]
        else:
            central_module_numbers = [
                56,57,58,59,60,
                71,72,73,74,75,
                86,87,89,90,
                101,102,103,104,105,
                116,117,118,119,120
            ]
        mask = np.zeros(11328, dtype=bool)
        data = retrieve_psct_pixel_pos(psct_camera_def)
        for module in central_module_numbers:
            selected_pixels = data['module_num']==module
            selected_pixels = selected_pixels.to_numpy()
            mask |= selected_pixels        
        return mask

def get_psct_pixels_for_given_modules(module_numbers):
    """_summary_

    Parameters
    ----------
    module_numbers : list
        module number(s) of the pixels you want to retrieve
    """
    with importlib.resources.open_binary(
        "psctsimpipe.data", 
        "psct_camera_pixel_positions.txt"
        ) as psct_camera_def:
        mask = np.zeros(11328, dtype=bool)
        data = retrieve_psct_pixel_pos(psct_camera_def)
        for module in module_numbers:
            selected_pixels = data['module_num']==module
            selected_pixels = selected_pixels.to_numpy()
            mask |= selected_pixels        
        return mask