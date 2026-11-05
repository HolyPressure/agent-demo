from fastapi import APIRouter

pathDemo = APIRouter(prefix="/path", tags=["url传参测试"])


@pathDemo.get(f"/emp/{id}",summary = '搜索员工')
def find_emp(id: int):
    print()
    return {'msg':'ok'}