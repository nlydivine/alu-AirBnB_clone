# AirBnB Clone - The Console

## Description

This is the first step of building a full AirBnB clone web application.
In this phase, we build a command-line interpreter (console) to manage
AirBnB objects such as Users, Places, States, Cities, Amenities and Reviews.

The console allows you to:
- Create new objects (User, Place, etc.)
- Retrieve objects from file storage
- Update attributes of objects
- Destroy objects
- List all objects

## Command Interpreter

### How to start it

**Interactive mode:**
```
$ ./console.py
(hbnb)
```

**Non-interactive mode:**
```
$ echo "help" | ./console.py
```

### How to use it

| Command | Usage | Description |
|---------|-------|-------------|
| `create` | `create <class>` | Creates a new instance and prints its id |
| `show` | `show <class> <id>` | Prints string representation of an instance |
| `destroy` | `destroy <class> <id>` | Deletes an instance |
| `all` | `all` or `all <class>` | Prints all instances, optionally filtered by class |
| `update` | `update <class> <id> <attr> <value>` | Updates an attribute of an instance |
| `quit` | `quit` | Exits the console |
| `EOF` | `Ctrl+D` | Exits the console |

### Examples

```
$ ./console.py
(hbnb) create User
7b3b4c08-1234-5678-abcd-ef1234567890
(hbnb) show User 7b3b4c08-1234-5678-abcd-ef1234567890
[User] (7b3b4c08-...) {'id': '...', 'created_at': ..., 'updated_at': ...}
(hbnb) all
["[User] (7b3b4c08-...) {...}"]
(hbnb) update User 7b3b4c08-1234-5678-abcd-ef1234567890 first_name "Betty"
(hbnb) destroy User 7b3b4c08-1234-5678-abcd-ef1234567890
(hbnb) quit
$
```

## Project Structure

```
alu-AirBnB_clone/
├── console.py              # Entry point of the command interpreter
├── README.md
├── AUTHORS
├── models/
│   ├── __init__.py         # Creates unique FileStorage instance
│   ├── base_model.py       # BaseModel class (parent of all models)
│   ├── user.py
│   ├── state.py
│   ├── city.py
│   ├── place.py
│   ├── amenity.py
│   ├── review.py
│   └── engine/
│       ├── __init__.py
│       └── file_storage.py # Handles JSON serialization/deserialization
└── tests/
    └── test_models/
        ├── __init__.py
        ├── test_base_model.py
        ├── test_file_storage.py
        └── test_user.py
```

## Authors

See [AUTHORS](./AUTHORS) file.
