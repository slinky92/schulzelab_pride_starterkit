#!/bin/bash -l

# The name of your job; be descriptive
#SBATCH --job-name=PXDXXXXXX_download_and_convert

# Where to save the output and error messages for your job?
# %x will fill in your job name, %j will fill in your job ID
#SBATCH --output=%x_%j.out
#SBATCH --error=%x_%j.err

#SBATCH --nodes=1

# How many tasks does your job need?
# This option advises the Slurm controller that job steps run within the
# allocation will launch a maximum of number tasks and to provide for
# sufficient resources. Defaults to one CPU per task.
#SBATCH --ntasks=1

# How much time does your job need to run?
# Format: Days-Hours:Minutes:Seconds
# Max: 5 days (tier3), 1 day (debug)
#SBATCH --time=0-06:00:00

# How much memory per CPU: MB=m (default), GB=g, TB=t
#SBATCH --mem-per-cpu=32g

# Your slurm account (created when you fill out the questionnaire)
#SBATCH --account=proteome

# The partition to run your job on.
# Debug is for troubleshooting your code and getting your job to run.
# When your job runs successfully, switch to tier3.
# We reserve the right to kill jobs running on debug without warning if we need
# to debug with or train a researcher.
#SBATCH --partition=tier3

# Load your software using spack

# module load gcc/9.3.0-gcc-9.3.0-hufzekvj
spack load mono@6.8.0.105
# module load python/3.11.4-gcc-11.2.0-bkeddnk5
source ../ursgal_venv/bin/activate

# The code you want to run to have the cluster download from database
python3.11 -u PXDXXXXXX_get_file_from_ftp_server_PRIDE.py

# The code you want to run after the files are downloaded
python3.11 -u PXDXXXXXX_convert_raw_to_mzml.py ../PXDXXXXXX