import sqlite3
from fastapi import FastAPI ,Request, Form
from pydantic import BaseModel , Field
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates= Jinja2Templates(directory="templates")

conn = sqlite3.connect("test.db", check_same_thread=False)


cursor= conn.cursor()

cursor.execute(''' create table if not exists Items2
                (item_id integer primary key  ,
                 name  text not null ,
                  desc text )
                 ''')

conn.commit()


# cursor.execute(""" insert into Items2 (item_id,name,desc)
#                     values (?,?,?)""" ,(3,"movies","avengers doomsday") )

# conn.commit()

# print("Record inserted successfully ")

cursor.execute(""" 
                 Select * from Items2""")

# table= cursor.fetchall()

# print(table)

# conn.close()

class items(BaseModel):
    id_  : int
    name : str
    desc : str


@app.post("/create_items")
def create_items(i:items):
      
      cursor.execute(""" insert into Items2 (item_id,name,desc)
                   values (?,?,?)""" ,(i.id_,i.name,i.desc ) )
      conn.commit()
      
      return {"message":"items stored sucessfully"}





@app.get("/display_items")
def get_items(req:Request):

    cursor.execute("SELECT * FROM Items2")

    data=cursor.fetchall()
    return templates.TemplateResponse(request=req,name="result.html",
    context={"table": data })
    


# UPDATE Items2 SET desc='S24' WHERE id=2;


@app.put("/update_item_desc/{item_id}/{desc}")
def update_item(item_id : int, desc: str ):

    # cursor.execute("""
    #                   UPDATE Items2 SET desc= S24 WHERE item_id=2 """)

    cursor.execute("""
                      UPDATE Items2 SET desc= ? WHERE item_id=? """,(desc,item_id))
    

    conn.commit()

    return {"msg ": "Item updated successfully"}
    

@app.put("/update_item_name/{item_id}/{name}")
def update_item(item_id : int, name: str ):

    # cursor.execute("""
    #                   UPDATE Items2 SET desc= S24 WHERE item_id=2 """)

    cursor.execute("""
                      UPDATE Items2 SET name= ? WHERE item_id=? """,(name,item_id))
    
    conn.commit()

    return {"msg ": "Item updated successfully"}


# Delete from table_name WHERE column=" ?"

# Delete from Items2 WHERE item_id=2;


@app.delete("/delete_item/{item_id}")
def delete_item(item_id : int):

    cursor.execute(""" DELETE FROM Items2 WHERE item_id=? """,(item_id,))
    conn.commit()

    return{"msg":"item deleted successfully"}
