def success(data=None):
    res = {
        "status": "success"
    }
    if data is not None:
        res["data"] = data
    return res


def error(message):
    return {
      "status": "error",
      "msg": message
    }


def pending(message):
    return {
      "status": "pending",
      "msg": message
    }