import argparse
import subprocess
import os

from psctsimpipe.SLURMScriptGen import create_slurm_script, submit_job
from psctsimpipe.Helpers import find_files

def main():
    parser = argparse.ArgumentParser(
        usage = """compress-corsika-binaries \\
            --input-dir <input_dir> \\
            --file-ext <ext>
            --output-dir <output_dir>
            [OPTIONS]
            """,
        description="""Tool to compress CORSIKA binaries in 
        a given directory using tar.
        """,
        epilog="""Example: \n 
         compress-corsika-binaries
        --input-dir /your/corsika/binaries/directory
        --file-ext telescope
        --output-dir my/directory/
        [OPTIONS]
        """
        )
    parser.add_argument(
        "--input-dir",
        help="path to directory where all CORSIKA files live."
    )
    parser.add_argument(
        "--file-ext",
        default="telescope",
        help="File extension to be searched for"
    )
    parser.add_argument(
        "--output-dir",
        help="""path for outputs, tarball, slurm scripts."""
    )
    # SLURM options
    parser.add_argument(
        "--conda_env",
        default=None,
        help="conda environment to activate. By default None"
    )
    parser.add_argument(
        "--email", 
        default="",
        help="Email for job notifications"
        )
    parser.add_argument(
        "--mem", 
        default="2G", 
        help="Memory per node (e.g., 1G, 10G, etc.)"
        )
    parser.add_argument(
        "--nodes", 
        default=1, 
        type=int, 
        help="Number of nodes requested"
        )
    parser.add_argument(
        "--n-tasks", 
        default=1, 
        type=int, 
        help="Number of task per CPU core"
        )
    parser.add_argument(
        "--cpus-per-task", 
        default=1, 
        type=int, 
        help="Number of CPU cores to use per task"
        )
    parser.add_argument(
        "-t", 
        "--t_exp", 
        default="2:00:00", 
        help="Time allocated before job expires (e.g., HH:MM:SS)"
        )
    parser.add_argument(
        "--partition", 
        default="128x24",
        help="Partition/queue name"
        )
    parser.add_argument(
        "--qos",
        default=None,
        help="Required to target VERITAS/SCT HB node. Set it to g-veritas if this is the case."
    )
    parser.add_argument(
        "--account",
        default=None,
        help="Required to target VERITAS/SCT HB node. Set it to g-veritas if this is the case"
    )
    parser.add_argument(
        "--mail-type", 
        default="NONE",
        help="Type of email notification to receive"
        )
    parser.add_argument(
        "--suprres_stdout_error", 
        default=True,
        help="Whether to suppress the standard output and error of slurm report, by default False"
    )

    args = parser.parse_args()
    
    files_to_compress = find_files(
        args.input_dir,
        search_pattern=f"*{args.file_ext}"
    )

    print(f"Found {len(files_to_compress)} *{args.file_ext} files in {args.input_dir} to be compressed.")

    for binary in files_to_compress:
        
        basename = os.path.basename(binary)
        job_name = basename.replace('telescope','compress')
        output_file = os.path.join(args.output_dir, f"{basename}.tar.gz")
        
        command = f"tar -C {args.input_dir} -czvf {output_file} {basename}"
        print(f"Submitting job to compress file {basename}. Compressed file will be written to {output_file}")

        script_path = create_slurm_script(
            job_name, 
            command, 
            None,
            args.conda_env,
            args.email, 
            args.output_dir, 
            args.mem, 
            args.nodes, 
            args.n_tasks,
            args.cpus_per_task,
            args.t_exp,
            args.partition,
            args.qos,
            args.account,
            args.mail_type,
            args.suprres_stdout_error
        )
        
        submit_job(script_path)
        print(f"Job submitted! SLURM script: {script_path}")
    
    
    print("Done submitting CORSIKA binaries compression jobs!")
    print("Delete uncompressed files afterwards if everything is looking fine.")
    print("C'est fini")

if __name__ == "__main__":
    main()