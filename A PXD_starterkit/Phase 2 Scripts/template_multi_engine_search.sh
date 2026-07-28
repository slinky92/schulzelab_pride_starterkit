#!/bin/bash -l

# The name of your job; be descriptive
#SBATCH --job-name=PXDXXXXXX_multi_engine_search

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
#Typically 2hrs / file
#SBATCH --time=0-02:30:00

# How much memory per CPU: MB=m (default), GB=g, TB=t
#SBATCH --mem-per-cpu=64g

# Your slurm account (created when you fill out the questionnaire)
#SBATCH --account=proteome

# The partition to run your job on.
# Debug is for troubleshooting your code and getting your job to run.
# When your job runs successfully, switch to tier3.
# We reserve the right to kill jobs running on debug without warning if we need
# to debug with or train a researcher.
#SBATCH --partition=tier3

spack load mono@6.8.0.105
source /shared/rc/proteome/Pseudomonas_aeruginosa_prideanalysis/ursgal_venv/bin/activate

# The code you actually need to run goes here
python -u PXDXXXXXX_multi_engine_search.py ../PXDXXXXXX/ ../databases/Pseudomonas_aeruginosa_PAO1_107_2024_06_21_cRAP_target-decoy_trypsin.fasta
