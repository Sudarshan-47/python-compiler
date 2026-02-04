from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run_code():
    code = request.json.get("code", "")

    try:
        compiled = compile(code, "<student_code>", "exec")
        local_env = {}
        exec(compiled, {}, local_env)

        output_vars = {k: v for k, v in local_env.items() if not k.startswith("__")}

        if "result" in output_vars:
            output = output_vars["result"]
        elif output_vars:
            output = output_vars
        else:
            output = "⚠️ No output generated"

        return jsonify({"status": "success", "output": str(output)})

    except SyntaxError as se:
        return jsonify({
            "status": "error",
            "output": f"Syntax Error ❌\nLine {se.lineno}: {se.msg}"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "output": f"Runtime Error ❌\n{str(e)}"
        })

if __name__ == "__main__":
    app.run(debug=True)
