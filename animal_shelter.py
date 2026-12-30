"""MongoDB access for the animal shelter dashboard."""

import os

from bson.objectid import ObjectId
from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """CRUD operations for the local animal shelter collection."""

    def __init__(self, username=None, password=None):
        """Use explicit credentials when supplied, otherwise read the environment."""
        if username is None:
            username = os.environ.get("AAC_MONGO_USERNAME")
        if password is None:
            password = os.environ.get("AAC_MONGO_PASSWORD")
        if not username or not password:
            raise ValueError(
                "Set AAC_MONGO_USERNAME and AAC_MONGO_PASSWORD before starting Jupyter "
                "or pass both credentials to AnimalShelter."
            )

        self.client = MongoClient(
            "localhost", 27017, username=username, password=password, authSource="admin"
        )
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        if data is None or not isinstance(data, dict):
            return False
        try:
            result = self.collection.insert_one(data)
            return bool(result.acknowledged)
        except PyMongoError:
            return False

    def get_next_record_number(self, field_name='rec_num'):
        """Return next sequential record number."""
        try:
            doc = self.collection.find(
                {field_name: {"$exists": True}}
            ).sort(field_name, -1).limit(1)

            docs = list(doc)
            if not docs:
                return 1

            try:
                return int(docs[0].get(field_name, 0)) + 1
            except (TypeError, ValueError):
                return 1

        except PyMongoError:
            return 1

    def create_document(self, data, assign_rec_num=False, rec_num_field='rec_num'):
        """Insert a document and return success status."""
        if data is None or not isinstance(data, dict):
            return False

        try:
            if assign_rec_num and rec_num_field not in data:
                data[rec_num_field] = self.get_next_record_number(rec_num_field)

            result = self.collection.insert_one(data)
            return bool(result.acknowledged)

        except PyMongoError:
            return False

    def read(self, query):
        """Read documents using find() and return a list."""
        if query is None or not isinstance(query, dict):
            return []

        try:
            return list(self.collection.find(query))
        except PyMongoError:
            return []

    def read_by_id(self, object_id):
        """Read a document by MongoDB _id."""
        try:
            oid = object_id if isinstance(object_id, ObjectId) else ObjectId(object_id)
            return self.read({"_id": oid})
        except Exception:
            return []

    def update(self, query, new_values):
        """Update documents matching query. Returns number modified."""
        if query is None or not isinstance(query, dict):
            return 0
        if new_values is None or not isinstance(new_values, dict):
            return 0

        try:
            # Allow caller to pass {"$set": {...}} or just {"field": "value"}
            update_doc = new_values if any(k.startswith("$") for k in new_values.keys()) else {"$set": new_values}
            result = self.collection.update_many(query, update_doc)
            return result.modified_count
        except PyMongoError:
            return 0

    def delete(self, query):
        """Delete documents matching query. Returns number deleted."""
        if query is None or not isinstance(query, dict):
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError:
            return 0
