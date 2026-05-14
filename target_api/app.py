from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400

        x = data.get('x')
        y = data.get('y')

        if x is None or y is None:
            return jsonify({"error": "Missing x or y parameter"}), 400

        # Convert to numbers
        x = float(x)
        y = float(y)

        # Validate complex constraints
        if x > 100 and y < -50 and (x + y) == 55:
            raise ValueError("CRITICAL: Obscure edge case triggered!")
            
        # Boundary condition check
        if y == 0 and x < 0:
            result = x / y  # Will raise ZeroDivisionError

        # Normal operation
        result = x + y
        
        return jsonify({"result": result, "status": "success"}), 200

    except ValueError as ve:
        # Simulating a server crash (HTTP 500)
        return jsonify({"error": str(ve)}), 500
    except ZeroDivisionError:
        # Simulating another crash (HTTP 500)
        return jsonify({"error": "System crashed due to zero division"}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/user_profile', methods=['POST'])
def user_profile():
    try:
        data = request.get_json()
        age = data.get('age')
        balance = data.get('balance')
        
        if age is None or balance is None:
            return jsonify({"error": "Missing age or balance"}), 400
            
        age = int(age)
        balance = float(balance)
        
        # Validate balance constraints
        if age == 42 and balance < 0:
            items = ["a", "b"]
            crash = items[5] 
            
        return jsonify({"status": "Profile active", "age": age, "balance": balance}), 200
    except IndexError:
        return jsonify({"error": "Fatal Index Error!"}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(port=5000, debug=True)
