import firebase_admin
from firebase_admin import credentials, firestore

try:
    # Check if the app is already initialized to avoid errors on re-runs
    if not firebase_admin._apps:
        cred = credentials.Certificate("google_credentials.json") # Make sure this path is correct
        firebase_admin.initialize_app(cred)
    print("Firebase Admin initialized successfully.")
except Exception as e:
    print(f"Error initializing Firebase Admin: {e}")
    exit() # Exit if initialization fails


def firestore_collections(collectionname):
    db = firestore.client()
    collection = db.collection(collectionname)
    snapshot_list = list(collection.get())
    print(f"Retrieved {len(snapshot_list)} DocumentSnapshot objects:")

    for snapshot in snapshot_list:
        print(f"Document ID: {snapshot.id}")
        print(f"Document Data: {snapshot.to_dict()}")
        print("-" * 10)

firestore_collections('users')

def find_user(userid):
    db.firestore.client()
    