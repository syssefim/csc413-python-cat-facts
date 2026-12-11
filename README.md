## CSC413 (SFSU) Python Cat Facts

Quick csc413 makeup assignment to convert [cat facts](https://github.com/csc413-2026-fall/catfacts-csv-sqlite-migration) endpoints from Java to Python.

## 💡 Installation and Usage

Install the project dependencies, then initialize the database:
```
python3 seed.py
```
Start the Flask server:
```
python3 app.py
```
Once the server is running, use these commands to test the endpoints:

```
curl -i http://localhost:6767/facts
curl -i http://localhost:6767/facts/1
curl -i -X POST http://localhost:6767/facts -d "cat_fact=Scar's cat was added into the game"
curl -i -X DELETE http://localhost:6767/facts/3
```



