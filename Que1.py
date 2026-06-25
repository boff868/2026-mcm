import cpuinfo
import psutil


def get_cpu_static_info():
    """
    获取CPU静态信息（型号、核心数、架构等）
    :return: 字典包含CPU静态信息
    """
    cpu_info = cpuinfo.get_cpu_info()
    # 获取核心数与线程数
    physical_cores = psutil.cpu_count(logical=False)  # 物理核心数
    logical_cores = psutil.cpu_count(logical=True)  # 逻辑线程数（超线程）

    result = {
        "CPU型号": cpu_info.get("brand_raw", "未知"),
        "架构": cpu_info.get("arch", "未知"),
        "指令集": cpu_info.get("flags", "未知"),
        "物理核心数": physical_cores,
        "逻辑线程数": logical_cores,
        "主频": f"{cpu_info.get('hz_advertised_friendly', '未知')}"
    }
    return result


# 测试
if __name__ == "__main__":
    cpu_static = get_cpu_static_info()
    print("=== CPU静态信息 ===")
    for key, value in cpu_static.items():
        print(f"{key}: {value}")
