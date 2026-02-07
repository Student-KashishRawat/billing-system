def bill():
    import mysql.connector as c
    conn=c.connect(
        host = "localhost",
        user="root",
        database = "YOUR_DATABASE",
        password = "YOUR_PASSWORD"
    )
    cursor = conn.cursor()
    id=int(input("enter order id "))
    product_name = input("enter the product name ")
    price=int(input("enter price of the product"))
    quantity = int(input("enter quantity of the product "))
    amount = price*quantity
    query="INSERT INTO store1 values(%s , %s , %s , %s , %s)"
    values = (id , product_name , price , quantity , amount)
    cursor.execute(query , values)
    conn.commit()
    print("Data Successfully inserted🪷")
    
    id=str(id)
    ext=".txt"
    x=id+ext
    f=open(x , "a")
    f.write(f"id is :{id}\n"f"product name is : {product_name}\n"f"price is : {price}\n"f"quantity is : {quantity}\n"f"amount is :{amount}" )

    f.close()

bill()


