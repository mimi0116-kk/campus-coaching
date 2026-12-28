"""校园活动报名系统：起始模板，仅提供启动检查接口。"""
from fastapi import FastAPI

app = FastAPI(title="Campus Events")


@app.get("/health")
def health() -> dict[str, str]:
    """Return a small response to confirm the server is running."""
    return {"status": "ok"}

# 第二课再添加活动查询；本周暂不实现报名、取消或数据库。
