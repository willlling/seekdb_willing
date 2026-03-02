# SeekDB 语义检索 Demo

基于 [OceanBase SeekDB](https://www.oceanbase.ai/) 的简单语义检索 Demo：建库、插入文档、用文本做向量查询并打印结果。

## 快速开始

### 1. 启动 SeekDB

使用 Docker 启动 seekdb（macOS / Linux 通用）：

```bash
docker run -d --name seekdb -p 2881:2881 oceanbase/seekdb:latest
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
# 或
pip install -U pyseekdb
```

### 3. 运行 Demo

```bash
python demo.py
```

预期：连接 seekdb → 创建 collection → 插入 5 条文档 → 对 `"artificial intelligence and machine learning"` 做语义查询并打印 Top 3 结果。

## 可选：Linux 嵌入式模式

在 **Linux** 下可使用嵌入式 seekdb（无需先启动 Docker），首次安装 `pyseekdb` 时会自带嵌入式引擎。指定数据目录即可：

```bash
export SEEKDB_PATH=./seekdb.db
python demo.py
```

macOS / Windows 仅支持连接远程 seekdb，请使用上述 Docker 方式。

## 链接

- 官网文档与教程：[https://www.oceanbase.ai/](https://www.oceanbase.ai/)
- SeekDB 仓库：[https://github.com/oceanbase/seekdb](https://github.com/oceanbase/seekdb)
- Python SDK：[https://github.com/oceanbase/pyseekdb](https://github.com/oceanbase/pyseekdb)
