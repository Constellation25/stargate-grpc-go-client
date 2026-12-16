from fastapi import FastAPI
app=FastAPI(title='stargate-grpc-go-client')
@app.get('/api/health')
def h(): return {'status':'ok','node':'stargate-grpc-go-client'}
