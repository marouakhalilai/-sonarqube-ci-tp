def summarize_data(data):
    result = {}
    result["count"] = len(data)
    result["total"] = sum(data)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(data) if data else 0
    result["maximum"] = max(data) if data else 0
    result["positive"] = sum(1 for x in data if x > 0)
    result["negative"] = sum(1 for x in data if x < 0)
    result["zero"] = sum(1 for x in data if x == 0)
    result["double_total"] = result["total"] * 2
    result["half_total"] = result["total"] / 2
    result["total_with_tax"] = result["total"] * 1.2
    result["total_without_tax"] = result["total"] / 1.2
    result["count_squared"] = result["count"] ** 2
    result["average_rounded"] = round(result["average"], 2)
    return result


def summarize_sales(sales):
    return summarize_data(sales)


def summarize_purchases(purchases):
    return summarize_data(purchases)