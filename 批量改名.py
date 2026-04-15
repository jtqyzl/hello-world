import os

def safe_batch_rename(folder_path, prefix="A"):
    # 1. 切换到目标目录
    if not os.path.exists(folder_path):
        print(f"错误：找不到路径 {folder_path}")
        return

    # 2. 获取并过滤文件（排除脚本本身及文件夹）
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    
    # 【核心功能1】：按修改时间排序 (mtime)
    # 这样可以确保你“最先拍的照片”或“最早创建的文件”被命名为 A1
    files.sort(key=lambda x: os.path.getmtime(os.path.join(folder_path, x)))

    print(f"检测到 {len(files)} 个文件，准备开始重命名...")

    # 【核心功能2】：两步走战略，防止文件名冲突
    # 第一步：先重命名为一个极罕见的临时名，防止 A1 命名时覆盖了原本就叫 A1 的旧文件
    temp_files = []
    for index, filename in enumerate(files, start=1):
        ext = os.path.splitext(filename)[1]
        old_path = os.path.join(folder_path, filename)
        temp_name = f"__TEMP_{index}__" + ext
        temp_path = os.path.join(folder_path, temp_name)
        
        os.rename(old_path, temp_path)
        temp_files.append((temp_path, ext))

    # 第二步：正式重命名为 A1, A2...
    for index, (temp_path, ext) in enumerate(temp_files, start=1):
        new_name = f"{prefix}{index}{ext}"
        new_path = os.path.join(folder_path, new_name)
        
        # 【核心功能3】：最终存在性检查
        if not os.path.exists(new_path):
            os.rename(temp_path, new_path)
            print(f"成功: {new_name}")
        else:
            print(f"警告：{new_name} 已存在，跳过该文件")

if __name__ == "__main__":
    # 使用时将 '.' 改为你文件夹的绝对路径，例如 "D:/Photos/Project"
    target_dir = "./test_folder" 
    safe_batch_rename(target_dir, "A")