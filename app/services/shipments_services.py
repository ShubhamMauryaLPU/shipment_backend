import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "shipments.json"
_data_lock = Lock()


def _load_shipments():
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def _save_shipments(shipments):
    # Write a complete temporary file before replacing the original.
    with TemporaryDirectory(dir=DATA_FILE.parent) as temp_directory:
        temp_file = Path(temp_directory) / DATA_FILE.name
        with temp_file.open("w", encoding="utf-8") as file:
            json.dump(shipments, file, indent=4, ensure_ascii=False, allow_nan=False)
            file.write("\n")
        temp_file.replace(DATA_FILE)


def read_shipment_data(shipment_id: str | None = None):
    with _data_lock:
        shipments = _load_shipments()

    if shipment_id is None:
        return shipments

    for shipment in shipments:
        if shipment["id"] == shipment_id:
            return shipment
    return None

def write_shipment_data(shipment: dict) -> bool:
    shipment_id = shipment["id"]

    # Keep another request from changing the list between loading and saving it.
    with _data_lock:
        shipments = _load_shipments()

        for existing_shipment in shipments:
            if existing_shipment["id"] == shipment_id:
                return False

        shipments.append(shipment)
        _save_shipments(shipments)

    return True


def update_shipment_service(shipment: dict, shipment_id: str) -> dict | None:
    with _data_lock:
        shipments = _load_shipments()
        for existing_shipment in shipments:
            if existing_shipment["id"] == shipment_id:
                existing_shipment.update(shipment)
                _save_shipments(shipments)
                return existing_shipment
    return None


def delete_shipment_service(shipment_id: str):
    print(shipment_id)
    with _data_lock:
        shipments = _load_shipments()
        for index, existing_shipment in enumerate(shipments):
            if existing_shipment["id"] == shipment_id:
                deleted_shipment = shipments.pop(index)
                _save_shipments(shipments)
                return deleted_shipment
    return None


def get_allshipment_with_filteration(
    weight: int | None = None,
    status: str | None = None,
    origin: str | None = None,
    destination: str | None = None,
    page: int = 1,
    limit: int = 5,
    sort_by:str="weight",
    order:str="asc"
):
    start = (page - 1) * limit
    shipments = read_shipment_data()
    matches = []

    for shipment in shipments:
        if weight is not None and shipment.get("weight") != weight:
            continue

        if status is not None and shipment.get("status") != status:
            continue

        if origin is not None and shipment.get("origin") != origin:
            continue

        if destination is not None and shipment.get("destination") != destination:
            continue
        matches.append(shipment)
    matches[start:start + limit]
    return sorted(matches,key=lambda matches:matches[sort_by],reverse=True if order=="desc" else False )