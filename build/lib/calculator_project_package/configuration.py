import os

from cognitive_framework_commons.common_operations.common_operations import CommonOperations
from new_dtect_logging.logger import DtectLogging

if __name__ == "__main__":
    # when debugging
    log_file_name = __file__.split(os.sep)[-2] + "_" + __file__.split(os.sep)[-1].split(".")[0]
    lobj_dtect_logger = DtectLogging(log_file_name)

else:
    # used in parent module
    lobj_dtect_logger = DtectLogging()

try:
    # =======================================================================
    # creates i/p used for reading configurations from a file.
    # =======================================================================
    lstr_config_file_path = os.path.dirname(
        os.path.realpath(__file__)) + os.path.sep + "data" + os.path.sep + "config.ini"
    ldict_sections_and_dict_of_properties = dict()
    ldict_sections_and_dict_of_properties["GENERAL"] = {

    }
    ldict_sections_and_dict_of_properties["ENVIRONMENT"] = {
        # "HOST_IP": "",
        # "PORT": "",
        "NUM1": "",
        "NUM2": "",
        "OPR": ""
    }

    # =======================================================================
    # read config
    # =======================================================================
    lobj_common_operations = CommonOperations()
    ldict_configurations = lobj_common_operations.read_all_configs(
        ldict_sections_and_dict_of_properties,
        lstr_config_file_path)

    # ===================================================================
    # set class variables
    # ===================================================================
    # HOST_IP = ldict_configurations["HOST_IP"]
    # PORT = int(ldict_configurations["PORT"])
    NUM1 = int(ldict_configurations["NUM1"])
    NUM2 = int(ldict_configurations["NUM2"])
    OPR = str(ldict_configurations["OPR"])

except Exception as ex:
    lobj_dtect_logger.logger.error("\nError: " + str(ex), exc_info=True)
