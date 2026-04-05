import configparser
from pyspark import SparkConf


def get_app_config(env):
    config = configparser.ConfigParser()
    config.read("configs/application.config")
    app_conf = {}
    for (key, val) in config.items(env):
        app_conf[key] = val
    return app_conf

def get_pyspark_conf(env):
    config = configparser.ConfigParser()
    config.read("configs/pyspark.config")
    pyspark_conf = SparkConf()
    for (key, val) in config.items(env):
        pyspark_conf.set(key, val)
    return pyspark_conf

