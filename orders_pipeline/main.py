import csv
from pathlib import Path
import json
import logging

from orders_pipeline import cleaning
from orders_pipeline.batch import OrderBatch

Base = Path(__file__).parent.parent
OUTPUT = Base/"output"
OUTPUT.mkdir(exist_ok=True)

##logging the data
logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s | %(levelname)s | %(message)s",
    handlers = [
        logging.StreamHandler(),
        logging.FileHandler(OUTPUT/"pipeline.log")
    ]
)

logging.info("Job Started")

##reading file
input_file = Base/"data"/"sample"/"orders.csv"
orders = []
with open(input_file, newline = "",encoding = 'utf-8') as f:
    for row in csv.DictReader(f):
        orders.append(row)

logging.info("read %d rows from %s", len(orders),input_file.name)

##cleaning data and loading into clean and rejected lists - using cleaning file
clean_orders = []
rejected_orders = []

for row in orders:
    try:
        clean_orders.append(
            cleaning.clean_row(row)
        )
    except(KeyError, ValueError) as e:
        rejected_orders.append({
            "raw" : row, "rejected_reason" : f"{type(e).__name__} : {e}"
        })
        logging.warning("rejected orders %s : %s : %s", row["order_id"], type(e).__name__, e)


##writing files
fields = ["order_id","customer","amount","qty","total","is_member","size"]
with open(OUTPUT/"clean_order_file.csv", 'w', newline = "", encoding = 'utf-8') as f:
    writer = csv.DictWriter(f, fieldnames = fields)
    writer.writeheader()
    writer.writerows(clean_orders)

with open(OUTPUT/'rejected_order_file.json','w', encoding = 'utf-8') as f:
    json.dump(rejected_orders,f ,indent = 2)

logging.info("wrote %d clean rows and %d rejects", len(clean_orders),len(rejected_orders))

##printing the summary - using batch file
batch_order = OrderBatch(clean_orders)

logging.info(batch_order.summary())

logging.info("Job Finished")
