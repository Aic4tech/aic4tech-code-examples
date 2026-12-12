ORDERS=[{"id":1,"customer":"Sample A","status":"paid"},
        {"id":2,"customer":"Sample B","status":"pending"}]
def get_orders():
    return {"ok": True, "data": ORDERS}
print(get_orders())
