
import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="4PmS9eeHQYq1BdV.root",
        password="bC25CGbJPe50Gpf1",
        database="student_task_manager",
        port=4000

    )
    return connection