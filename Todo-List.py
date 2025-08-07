import mysql.connector

host = input("What is the host?")
user = input("What is the user?")
password = input("What is the password?")
database = input("What is the database name?")

try:
    conn = mysql.connector.connect(
        host = host,
        user = user,
        password = password,
        database = database
    )
    print("Connected to MySQL database successfully!")
except mysql.connector.Error as err:
    print(f"Error: {err}")

# a cursor is something that allows to write input and execute line statements
cursor = conn.cursor()

print("Starting Todo Application . . .\n")

while True:

    #Input
    print("Options:")
    print("\n<q> quit")
    print("<t> create a todo list   \n<s> show a todo list")
    print("<a> show all todos   \n<i> insert entry")
    print("<d> drop todo   \n<DROP ALL> clear calender\n")
    input_char = input("Waiting for input: ")

    #Quit
    if(input_char == 'q'):
        print("\nQuitting\n")
        break

    #Create Todo List
    if(input_char == 't'):
        table_name = input("What would you like to call your todo list? ")
        create_table_sql = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
                entry_id INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(25),
                Date DATE,
                Duration TIME,
                Ranking INT
            )
            """
        cursor.execute(create_table_sql)
        
        print(f"Created {table_name}.\n")

    #Select all from table
    if(input_char == 's'):
        table_name = input("What list should I select? ")
        cursor.execute(f"select * from {table_name}\n")
        results = cursor.fetchall()
        for row in results:
            print(row)
        print(f"Selected all from {table_name}")
    
    #List all table names
    if(input_char == 'a'):
        cursor.execute("SHOW TABLES;")
        results = cursor.fetchall()
        table_names = [t[0] for t in results]
        for name in table_names:
            print(name)
        print(f"Listed all tables.\n")

    #Drop todo
    if(input_char == 'd'):
        table_name = input("What list should I drop? ")
        cursor.execute(f"DROP TABLE IF EXISTS {table_name};")
        print(f"Dropped {table_name} if it exists.\n")
    
    if(input_char == "DROP ALL"):

        ans = input("Are you sure you want to drop all? (y/n)")
        if(ans == 'y'):
            print("Dropping all tables.\n")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
            cursor.execute("SHOW TABLES;")
            results = cursor.fetchall()
            table_names = [t[0] for t in results]
            for name in table_names:
                print(f"Dropping {name}")
                cursor.execute(f"DROP TABLE IF EXISTS `{name}`;")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")

    #Insert into todo
    if(input_char == "i"):
        list_name = input("What list should we insert into? ")
        # Title
        entry_title = input("What should we call this todo list entry? ")
        # Date
        entry_date = input("When will this happen? (yyyy/mm/dd) ")
        # Duration
        entry_duration = input("How long will it last for? ")
        # Priority
        entry_priority = input("What priority is this task? (1-10) ")
        statement = (
            f"INSERT INTO {list_name} "
            f"VALUES (0, \"{entry_title}\", '{entry_date}', '{entry_duration}', {entry_priority})"
        )
        cursor.execute(statement)

        print("Inserting entry.\n")



#if we alter the data base with things like INSERT, UPDATE, or DELETE
# then we need to commit those changes.
conn.commit()
# Close the cursor and connection objects to release our resources 
cursor.close()
conn.close()