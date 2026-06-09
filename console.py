#!/usr/bin/python3
"""This module is the entry point of the AirBnB clone command interpreter.
It provides an interactive shell to manage AirBnB objects."""
import cmd
from models import storage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.place import Place
from models.amenity import Amenity
from models.review import Review


CLASSES = {
    "BaseModel": BaseModel,
    "User": User,
    "State": State,
    "City": City,
    "Place": Place,
    "Amenity": Amenity,
    "Review": Review,
}


class HBNBCommand(cmd.Cmd):
    """Command interpreter for the AirBnB clone project.
    Supports create, show, destroy, all, and update commands."""

    prompt = "(hbnb) "

    def do_quit(self, line):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, line):
        """Exit the program on EOF (Ctrl+D)."""
        print()
        return True

    def emptyline(self):
        """Does nothing when an empty line is entered."""
        pass

    def do_create(self, line):
        """Creates a new instance of a class, saves it, and prints the id.
Usage: create <class name>"""
        if not line:
            print("** class name missing **")
            return
        if line not in CLASSES:
            print("** class doesn't exist **")
            return
        obj = CLASSES[line]()
        obj.save()
        print(obj.id)

    def do_show(self, line):
        """Prints the string representation of an instance.
Usage: show <class name> <id>"""
        args = line.split()
        if len(args) == 0:
            print("** class name missing **")
            return
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        objects = storage.all()
        if key not in objects:
            print("** no instance found **")
            return
        print(objects[key])

    def do_destroy(self, line):
        """Deletes an instance based on the class name and id.
Usage: destroy <class name> <id>"""
        args = line.split()
        if len(args) == 0:
            print("** class name missing **")
            return
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        objects = storage.all()
        if key not in objects:
            print("** no instance found **")
            return
        del objects[key]
        storage.save()

    def do_all(self, line):
        """Prints all string representations of instances, optionally by class.
Usage: all [class name]"""
        objects = storage.all()
        if line:
            if line not in CLASSES:
                print("** class doesn't exist **")
                return
            result = [
                str(obj) for key, obj in objects.items()
                if key.startswith(line + ".")
            ]
        else:
            result = [str(obj) for obj in objects.values()]
        print(result)

    def do_update(self, line):
        """Updates an instance by adding or updating an attribute.
Usage: update <class name> <id> <attribute name> <attribute value>"""
        args = line.split()
        if len(args) == 0:
            print("** class name missing **")
            return
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        objects = storage.all()
        if key not in objects:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        obj = objects[key]
        attr_name = args[2]
        attr_value = args[3].strip('"')

        # Cast to existing attribute type if applicable
        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            try:
                attr_value = attr_type(attr_value)
            except (ValueError, TypeError):
                pass

        setattr(obj, attr_name, attr_value)
        obj.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()

