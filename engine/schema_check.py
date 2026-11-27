"""Offline check of the explicitly used JSON Schema vocabulary.

Supports this repository's data shapes (types, $ref, required, additionalProperties,
properties, items, minLength, minItems, enum, const, format=date).
Not a general JSON Schema Draft 2020-12 implementation.
"""
import datetime as dt
import json
from pathlib import Path

SCHEMA_PATH=Path(__file__).resolve().parents[1]/"schemas"/"research-record.v2.schema.json"

def _type_ok(value,kind):
    if kind=="object": return isinstance(value,dict)
    if kind=="array": return isinstance(value,list)
    if kind=="string": return isinstance(value,str)
    if kind=="null": return value is None
    if kind=="boolean": return isinstance(value,bool)
    if kind=="integer": return isinstance(value,int) and not isinstance(value,bool)
    if kind=="number": return isinstance(value,(int,float)) and not isinstance(value,bool)
    return False

def validate_shape(data,schema=None):
    if schema is None:
        schema=json.loads(SCHEMA_PATH.read_text())
    errors=[]
    def walk(value,rule,where):
        if "$ref" in rule:
            ref=rule["$ref"]
            if not ref.startswith("#/$defs/"):
                errors.append(where+": unsupported ref "+ref)
                return
            target=schema.get("$defs",{}).get(ref.split("/")[-1])
            if target is None:
                errors.append(where+": unknown schema ref "+ref)
                return
            walk(value,target,where)
            return
        kinds=rule.get("type")
        if kinds is not None:
            allowed=kinds if isinstance(kinds,list) else [kinds]
            if not any(_type_ok(value,kind) for kind in allowed):
                errors.append(where+": expected "+"/".join(allowed))
                return
        if "const" in rule and value!=rule["const"]:
            errors.append(where+": wrong constant")
        if "enum" in rule and value not in rule["enum"]:
            errors.append(where+": value outside enumerated choices")
        if isinstance(value,str):
            if len(value)<rule.get("minLength",0):
                errors.append(where+": string too short")
            if rule.get("format")=="date":
                try:
                    if dt.date.fromisoformat(value).isoformat()!=value:
                        raise ValueError("bad calendar date format")
                except ValueError:
                    errors.append(where+": not a YYYY-MM-DD date")
        if isinstance(value,list):
            if len(value)<rule.get("minItems",0):
                errors.append(where+": too few items")
            if "items" in rule:
                for i,item in enumerate(value):
                    walk(item,rule["items"],where+"["+str(i)+"]")
        if isinstance(value,dict):
            required=rule.get("required",[])
            for key in required:
                if key not in value:
                    errors.append(where+"."+key+": missing required key")
            properties=rule.get("properties",{})
            if rule.get("additionalProperties") is False:
                for key in value:
                    if key not in properties:
                        errors.append(where+"."+key+": unknown key")
            for key,subrule in properties.items():
                if key in value:
                    walk(value[key],subrule,where+"."+key)
    walk(data,schema,"record")
    return errors
