from datetime import datetime

from test import test1


BEGINNING_TIME = datetime(2024, 1, 12, 15, 15, 00)
beginning_time = datetime.utcfromtimestamp(BEGINNING_TIME.timestamp())

for i in range(50):
    test1.apply_async(args=(i,), eta=beginning_time)
# test1.apply_async(args=(5,), eta=beginning_time)
