import os
from timeit import default_timer as timer

from new_dtect_logging.logger import DtectLogging


# Decorator function for time consumption of methods
def time_it(func):
    def run(*args, **kwargs):
        # start timer
        start_time = timer()

        # runs the function passes as input to decorator function
        result = func(*args, **kwargs)

        # end timer
        end_time = timer()

        # calculate time consumed
        time_taken = end_time - start_time

        # round up time
        round_time = round(time_taken, 2)

        # add log info
        lobj_dtect_logger.logger.debug(
            f"Time Taken By Module {func.__name__}: " + str(round_time)
        )

        # return results
        return result

    # call run  function
    return run


if __name__ == "__main__":
    # when debugging
    log_file_name = __file__.split(os.sep)[-2] + "_" + __file__.split(os.sep)[-1].split(".")[0]
    lobj_dtect_logger = DtectLogging(log_file_name)

else:
    # used in parent module
    lobj_dtect_logger = DtectLogging()


@time_it
def add(pint_a, pint_b):
    try:
        lint_c = pint_a + pint_b
        lobj_dtect_logger.logger.info(f"The output of the addition function is - {str(lint_c)}")
        return lint_c
    except Exception as e:
        lobj_dtect_logger.logger.error(f"there was an error during addition, response - {str(e)}", exc_info=True)
        raise e


def sub(pint_a, pint_b):
    try:
        lint_c = pint_a - pint_b
        lobj_dtect_logger.logger.info(f"The output of the subtraction function is - {str(lint_c)}")
        return lint_c
    except Exception as e:
        lobj_dtect_logger.logger.error(f'An error during subtraction function occurred: {str(e)}', exc_info=True)
        raise e


def multiply(pint_a, pint_b):
    try:
        lint_c = pint_a * pint_b
        lobj_dtect_logger.logger.info(f"The output of the multiplication function is - {str(lint_c)}")
        return lint_c
    except Exception as e:
        lobj_dtect_logger.logger.error(f'An error occurred during multiplication function : {str(e)}', exc_info=True)
        raise e


def divide(pint_a, pint_b):
    try:
        lint_c = pint_a / pint_b
        lobj_dtect_logger.logger.info(f"The output of the addition function is - {str(lint_c)}")
        return lint_c
    except ZeroDivisionError as e:
        lobj_dtect_logger.logger.error(f'An error occurred: {str(e)}', exc_info=True)
        return "Error: Division by zero"
    except Exception as e:
        lobj_dtect_logger.logger.error(f'An error occurred: {str(e)}', exc_info=True)
        raise e
