import union
from fastapi import APIRouter

urlDemo = APIRouter(prefix="/api", tags=["url传参测试"])

@urlDemo.get("/emp",summary = '搜索员工')
def find_all_emp(id: union[int,None],name: str):
    print('查询所有员工')
    return {'msg':'ok'}
