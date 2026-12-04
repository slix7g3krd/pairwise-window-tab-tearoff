# pairwise-window-tab-tearoff

## 领域

应用开发

## 主题

标签拖出与窗口合并

## 说明

拖出按标签粒度、窗口按落点定位、关闭按所有权清理。

## 目录

- `desktop/__init__.py`
- `desktop/tabtearoff.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_tabtearoff.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
