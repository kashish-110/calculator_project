import os

from new_dtect_logging.logger import DtectLogging

from calculator_project_package.Helper import add, sub, multiply, divide
from calculator_project_package.configuration import NUM1, NUM2, OPR

# Configure logging
if __name__ == "__main__":
    lstr_log_file_name = __file__.split(os.sep)[-2] + "_" + __file__.split(os.sep)[-1].split(".")[0]
    lobj_dtect_logger = DtectLogging(lstr_log_file_name)
else:
    lobj_dtect_logger = DtectLogging()


class CalculatorProjectPackage:
    def __init__(self, pint_num1=None, pint_num2=None, pstr_opr=None):
        try:
            if pint_num1 is not None:
                self.lint_num1 = pint_num1
            else:
                self.lint_num1 = NUM1
            if pint_num2 is not None:
                self.lint_num2 = pint_num2
            else:
                self.lint_num2 = NUM2
            if pstr_opr is not None:
                self.lstr_operator = pstr_opr
            else:
                self.lstr_operator = OPR

            lobj_dtect_logger.logger.info("User inputs received")

        except Exception as e:
            lobj_dtect_logger.logger.error(f"Initialization error: {str(e)}", exc_info=True)
            raise e

    def calculator_func(self):
        try:
            if self.lstr_operator == '+':
                lint_result = add(self.lint_num1, self.lint_num2)
                lobj_dtect_logger.logger.info(f"Addition result: {lint_result}")
                return lint_result
            elif self.lstr_operator == '-':
                lint_result = sub(self.lint_num1, self.lint_num2)
                lobj_dtect_logger.logger.info(f"Subtraction result: {lint_result}")
                return lint_result
            elif self.lstr_operator == '*':
                lint_result = multiply(self.lint_num1, self.lint_num2)
                lobj_dtect_logger.logger.info(f"Multiplication result: {lint_result}")
                return lint_result
            elif self.lstr_operator == '/':
                lint_result = divide(self.lint_num1, self.lint_num2)
                lobj_dtect_logger.logger.info(f"Division result: {lint_result}")
                return lint_result
            else:
                lobj_dtect_logger.logger.warning(f"Invalid operator: {self.lstr_operator}")
                return None

        except Exception as e:
            lobj_dtect_logger.logger.error(f"Unexpected error: {str(e)}", exc_info=True)
            return e
