##############################################################################################################################
# coding=utf-8
#
# find_supervocalics.py -- find the supervocalics in a word list file
#
# Copyright (c) 2026 Mark Sattolo <epistemik@gmail.com>

__author__ = "Mark Sattolo"
__author_email__ = "epistemik@gmail.com"
__python_version__ = "3.6+"
__created__ = "2024-06-25"
__updated__ = "2026-11-29"

import time
from argparse import ArgumentParser
from sys import path, argv
path.append("/home/marksa/git/Python/utils")
from mhsUtils import *
from mhsLogging import *

start = time.perf_counter()
INPUT_FILE = "input/scrabble-plus.json"
VOWELS = "AEIOU"
MIN_WORD_SIZE = 6
MAX_PRINT = 30

def run():
    """From a word list file, find all the supervocalics and supervocalickYs."""
    vocalics = []
    vocalicky = []
    inf = open(input_file)
    wif = json.load(inf) if input_file.endswith(osp.extsep + JSON_LABEL) else inf
    for item in wif:
        cword = get_clean_word(item)
        if len(cword) >= MIN_WORD_SIZE:
            for vowel in VOWELS:
                if cword.count(vowel) != 1:
                    break
            else:
                # save SupervocalickYs separately
                if cword.count("Y") == 1:
                    vocalicky.append(cword)
                else:
                    vocalics.append(cword)

    num_solys = len(vocalicky)
    num_solns = len(vocalics)
    total_solns = num_solys + num_solns
    lgr.info(f"Total Supervocalic count = {total_solns}")
    vocalicky.sort()
    vocalics.sort()

    # display some of the solutions
    skip = 1 if num_solns <= MAX_PRINT else num_solns // MAX_PRINT + 1
    lgr.debug(f"skip = {skip}")
    lgr.info(f"{'Sample of' if skip > 1 else 'ALL'} Supervocalics:")
    ct = 0
    for val in vocalics:
        ct += 1
        if ct % skip == 0:
            lgr.info(f"\t{val}")
    yskip = 1 if num_solys <= MAX_PRINT else num_solys // MAX_PRINT + 1
    lgr.debug(f"yskip = {yskip}")
    yct = 0
    lgr.info(f"{'Sample of' if yskip > 1 else 'ALL'} SupervocalickYs:")
    for yval in vocalicky:
        yct += 1
        if yct % yskip == 0:
            lgr.info(f"\t{yval}")
    lgr.info(f">> {yct if yct > 0 else 'NO'} SupervocalickY{'' if yct == 1 else 's'}!\n")

    lgr.info(f"\nsolve, sort and display elapsed time = {time.perf_counter() - start}")

    if save_option:
        save_dict = {f"{list_name}":{"Supervocalics":vocalics, "SupervocalickY":vocalicky}}
        save_name = save_to_json("Supervocalics", save_dict)
        lgr.info(f"Saved output to file '{save_name}'.")

def set_args():
    arg_parser = ArgumentParser(description="from a word list file, find all the supervocalics and supervocalickYs",
                                prog=f"python3 {get_filename(__file__)}")
    # optional arguments
    arg_parser.add_argument('-s', '--save', action="store_true", default=False, help="Write the results to a JSON file")
    arg_parser.add_argument('-n', '--name', type=str, default=f"Results: {get_current_date()}",
                            help="if saving results to a file, optional name for the list of results")
    arg_parser.add_argument('-f', '--file', type=str, default=INPUT_FILE,
                            help=f"path to a file with a list of candidate words; DEFAULT = '{INPUT_FILE}'")
    return arg_parser

def get_args(argl:list):
    args = set_args().parse_args(argl)

    lgr.info(f"save option = {args.save}")
    if args.save:
        lgr.info(f"saved results list name = '{args.name}'.")

    if not osp.isfile(args.file):
        raise Exception(f"File path '{args.file}' does not exist.")
    lgr.info(f"using word file '{args.file}'")

    return args.save, args.name, args.file


log_control = MhsLogger( get_base_filename(__file__), con_level = DEFAULT_LOG_LEVEL )

if __name__ == '__main__':
    lgr = log_control.get_logger()
    code = 0
    try:
        save_option, list_name, input_file = get_args(argv[1:])
        lgr.info("START MAIN LOGGING.")
        run()
    except KeyboardInterrupt as mki:
        lgr.exception(mki)
        code = 13
    except ValueError as mve:
        lgr.exception(mve)
        code = 27
    except Exception as mex:
        lgr.exception(mex)
        code = 66
    lgr.info(f"\n\tTotal elapsed time = {time.perf_counter() - start} seconds.")
    exit(code)
