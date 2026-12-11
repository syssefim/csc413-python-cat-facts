from flask import Flask, request
import sqlite3

app = Flask(__name__)









@app.route("/facts")
def get_all_facts():
    conn = sqlite3.connect("catfacts.db")
    cat_facts = conn.execute("SELECT id, fact FROM facts;").fetchall()
    conn.close()

    return [{"id": fact[0], "fact": fact[1]} for fact in cat_facts], 200





@app.route("/facts/<id>")
def get_facts_by_id(id):
    conn = sqlite3.connect("catfacts.db")
    cat_fact = conn.execute("SELECT id, fact FROM facts WHERE id == ?", (id,)).fetchone()
    conn.close()


    if cat_fact is None:
        return {"error": "cat fact not found 😿"}, 404
    else: 
        return {"id": cat_fact[0], "fact": cat_fact[1]}, 200






# To test:
# curl -i -X POST http://localhost:6767/facts -d "cat_fact=Scar's cat was added into the game"
@app.route("/facts", methods=["POST"])
def create_fact():
    cat_fact_to_add = request.form.get("cat_fact")

    if not cat_fact_to_add or not cat_fact_to_add.strip():
        return {"error": "a cat fact is required 😾"}, 400

    conn = sqlite3.connect("catfacts.db")

    try:
        conn.execute("INSERT INTO facts (fact) VALUES (?)", (cat_fact_to_add,))
        conn.commit()
        conn.close()

        return {"success": "cat fact successfully added!"}, 201
    except:
        conn.close()
        return {"error": "insert failed 😿"}, 400
    



# To test:
# curl -i -X DELETE http://localhost:6767/facts/3
@app.route("/facts/<id>", methods=["DELETE"])
def delete_fact(id):
    conn = sqlite3.connect("catfacts.db")
    cursor = conn.execute("DELETE FROM facts WHERE id == ?", (id,))
    conn.commit()
    conn.close()


    if cursor.rowcount == 0:
        return {"error": "cat fact not found 😿"}, 404
    return {"success": "cat fact deleted"}, 200









if __name__ == "__main__":
    app.run(port=6767, debug=True)




"""
/** GET /facts */
        void getAllFacts(HttpExchange exchange) throws IOException {
            sendJson(exchange, 200, facts);
        }

        /** GET /facts/{id} */
        void getFactById(HttpExchange exchange, int id) throws IOException {
            for (CatFact fact : facts) {
                if (fact.id() == id) {
                    sendJson(exchange, 200, fact);
                    return;
                }
            }
            sendJson(exchange, 404, new ErrorBody("no fact with id " + id));
        }

        /** POST /facts */
        void createFact(HttpExchange exchange) throws IOException {
            String body = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);

            NewFact input;
            try {
                input = gson.fromJson(body, NewFact.class);
            } catch (JsonParseException e) {
                sendJson(exchange, 400, new ErrorBody("body must be JSON like {\"fact\": \"...\"}"));
                return;
            }
            if (input == null || input.fact() == null || input.fact().isBlank()) {
                sendJson(exchange, 400, new ErrorBody("\"fact\" is required and cannot be blank"));
                return;
            }
            String text = input.fact().trim();
            if (text.contains("\n") || text.contains("\r")) {
                // One fact per line is how facts.csv is laid out.
                sendJson(exchange, 400, new ErrorBody("\"fact\" must be a single line"));
                return;
            }

            CatFact created = new CatFact(nextId, text);
            appendToCsv(created);
            facts.add(created);
            nextId++;

            exchange.getResponseHeaders().set("Location", "/facts/" + created.id());
            sendJson(exchange, 201, created);
        }
"""