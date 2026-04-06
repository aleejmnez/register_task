## task management system 
This project consists of a simple task management system.
Following the CRUD model, which allows the user to create, read, update, and delete information, helps with task management.

## features: 
the project is Structured into the following way:

- **main.py**
Entry point of the application. It initializes and runs the system. 

-**Menu.py**: It contains the user interface logic
Welcome to menu of task management
----------------
1- Register new task
2- Show task added
3- Search task
4- Update task
5- Delete task
6- Exit
---------------------------------------------------
Please choose an option 1-6: 

- **Process.py**
Contains the core functionalities of the system, including into the following:

**register task**: 
---------------------------------------------------
Here the user enters the title, description, priority, and status of the task.
Add the ID of the task: 1122
Enter the title of the task: Python
Enter the description of the task: Search about loops
Enter the priority of the task: Options High, medium or Low: High
Enter the status of the task: Complete
---------------------------------------------------

**Show task**: 
---------------------------------------------------
All added tasks are displayed.
-------------Show task added-------------------------
The Title of the task is: Python
The Id of the task is: 1122
The Description of the task is: Search about loops
The Priority of the task is: High
The Status of the task is: Complete
-----------------------------------------------------

**search task**:
---------------------------------------------------
---------Search information of the task-------------
The Title of the task is: Python
The Id of the task is: 1122
The Description of the task is: Search about loops
The Priority of the task is: High
The status of the task is: Complete
-----------------------------------------------------
**Update task**: 
---------------------------------------------------
The task to be updated is searched using the id.
----------------UPDATED INFORMATION----------------
Updated Title task: Css
Update Description task: Search about loops
Update Priority task: High
Updated status task: Complete
---------------------------------------------------

**Delete task**: 
---------------------------------------------------
The task with the id is deleted.
Enter the Id of the task to delete: 1122
The information '1122' deleted successfully.
---------------------------------------------------
-**validations.py**: Provides input validation utilities to ensure data integrity, such as numerical checks and non-empty inputs. 



## How to run the project: 
python3 app.py


## flowchart: [Register task ](https://viewer.diagrams.net/?tags=%7B%7D&lightbox=1&highlight=0000ff&edit=_blank&layers=1&nav=1&dark=auto#R%3Cmxfile%3E%3Cdiagram%20name%3D%22P%C3%A1gina-1%22%20id%3D%227EL05BM-aA-L4HOrXu-2%22%3E7Vxdc5s4FP01mdl98I6R%2BPJjEqfdzrSdbtydbp92iFEMW4y8Qk7s%2FvoKgwwIx1UcXUdOmpeYiyTg6OjqXOnCGb6cr96yaJF8oDHJztAwXp3h8RkSf64j%2FpWWdWVxRuVhaZmxNK5tjWGSfie1cVhbl2lMik5BTmnG00XXOKV5Tqa8Y4sYo%2FfdYrc06151Ec1IzzCZRlnf%2BiWNeVJZQxQ09j9JOkvklR1%2FVJ2ZR7Jw%2FSRFEsX0vmXCV2f4klHKq1%2Fz1SXJSvQkLlW9Nw%2Bc3d4YIznXqfD%2By7%2FfLy6Xg%2Blfb28%2Bf70O%2BfTL9cCrWiFxD4Wm2dpU0CWbkj1tyXJ8LcErm53Uh5TxhM5oHmVXjfWC0WUek%2FIOh%2BKoKfOe0oUwOsL4H%2BF8XRMjWnIqTAmfZ%2FXZmhIRmxG%2B597cqtxdlC3re9v2gOAuoXPC2VoUYCSLeHrXBSOqOTTblmtgFj9qpB%2BB%2Bh6QW%2BBlmSB5CdJ9knIyWUQb9O%2FFQNsFQevRJgIOXlsJ42TVukT%2FkZMWfb2aq%2FcN1aWpbsQd1pSpB%2FTAkSPVOEojg9x0LeZmaBc3nVcCu%2BStLbjj14I7Mo37puo5Y9G6VWBB05wXrZY%2FlYaWI3OHHUfm%2BEOlD6sWmx7d3toTOtnkfGt1J1s24QavBXffKtyDk5%2FDxV2y9T91%2Fc3B1%2FLgD08ejlftk%2BN1faQ79w%2Bf2D27nZszDLvebaSItOrG6lpKJxvwc%2B7Dvdz03mNl7RnyM9HYRZzeiZ%2Bz8ucHki9FIbrgKc3Fo52LE9G8bCi%2FKRabRqo64ila1Xa05AxEO9dklhacMPHzI7nf9F%2FxTbsJVDYxSeijK%2BJNRRKxafLYqm5Z9e9FHHHSVD0MAa9sakwy8vSm%2FLKpq1XKdVs4IFTZxh2tWMVxu8EK9rujYIA9IEeHTKrm0OIJBtmlmkMIR6P6gmosHMBRfwdFUZeiAzzc76nNUdSkBpKDz06O2iWCJFZmSdqfbYAI6uAjERQbJSh6PoIajmx76g4poet2iflI6k5ia5bQGxVUdFUQDKUdRRxvGW6c0q7J%2BMexOfB0LVvFBIlAdqltGIp6SKHoEIqivknlKpcfXqLXDRWvgVSvAe11fQhK6waCeoGfNN0w1WIg4tMYNuHRhg0yuVyPrFbTyCrPjkDU9A4un8exKCN8ffSUdaV38VNqf065eCLd0mNSTFm6WQurLqpX7RNLKUv5WrvChEd8WUCv5fwsUHYCsLGtpW8P358%2FPwiksI9RqECElCkKq4GBOYhMClv0jKrh5%2B7PLmGL0WsBHjtWAY%2B05BdL6PxG%2BMbHO4V3%2BZ1ol26eiMwXwh3jN1B%2BYutv4V0pyAKtmLE2yvw3Mev8v6SbeTa%2FpWwebeY%2BCeD25O8HAamzkqDgGELhiLVUj3g63oVuF7IFZ%2FQbuaQZZcKY07wc1bdplimmKEtnQkiMp%2BKKRNgvSvzSaZSd1yfmaRzvcAm97lqT4qAOwP0O8BUme8ciMjaZuYF3qAl7%2FK5dqRt4D86He5B64TzteA16W%2BKTPLz9CeNEeivsCI7F%2BITdyEcK5UUCBX8XDH%2BtZUkLIwtVMWAPaiddvjFgxtHavJUuWWaJo3VNRhZWA49HVgGPtTTySUQWSFmj6e1MmmOrb5KtI4vZ6np2sXWkw9ZH6zG57%2FuQIlOlWK3QBBd5Ut3ykdSaunmMwXLKXK2Y72RjZ6yqXrhd%2BFNWvXDBM1JlL1wHaMleSzsALOxQ03gw2GalnEJOLexQ5YQLxlDPpPh1bRa%2Fnl1Rh2f0tTergbdrP8N9OVGHp%2BZDDqEkmfeyJZmvvC%2BBHDAgTeb6ejvmMnuGvV3J6N4enIHCtypQE%2FCh4VLmTrbCNhgqqwmUGE46%2FBK3O8Stp2ZLgr024GmJW0vxh4vufOdovtxkLpBnc0qKZ1cukAeSEbzNb%2F%2FJ5uhx%2FLYLtoLsaQlg%2B4JiVe16YAPbdw0ObB9ZPLB9bNXA9sNXA7xdmxsSqxcQFIdqUAwmgH2t5fWTDYpHI6cLJFh2iG8yKJYjy85hb1dQ7GuFEFBBcSxftQIPitXXo7ALJR0CZJLKNscEgV3Luj5ITDAWBM0a6S%2BZWoUDx%2BOrC5YYKb%2Fa%2BmsRoTv3HU1EyJ49yQ4AW0UL1bRLsJ2NYI9%2FtjkaVmWuD7aJHpiMhgNs8ZRm1wsAgVZ4oc3MqFhU3wm%2FTVclls%2BXzTAAW9oKtESAQciAEOtt7ILN%2F6HW9HO4%2B2t9Ec8MUr20RCd4OrvEYfM9%2Buq7Fc1n%2FfHVDw%3D%3D%3C%2Fdiagram%3E%3C%2Fmxfile%3E#%7B%22pageId%22%3A%227EL05BM-aA-L4HOrXu-2%22%7D)

## Autor:
Alejandra Jimenez. 

## Link grabacion 
