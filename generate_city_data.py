# generate_city_data.py
import csv, random, os
from faker import Faker
from datetime import date, timedelta
from tqdm import tqdm

fake = Faker()
OUT = 'data'
os.makedirs(OUT, exist_ok=True)

# Config: adjust sizes depending on your laptop
N_CITIZENS = 20000        # change to 100k+ if you have resources
N_ADDRESSES = 30000
N_FACILITIES = 3000
N_STOPS = 3000
N_ROUTES = 200
AVG_STOPS_PER_ROUTE = 30
N_EVENTS = 2000
N_ACCOUNTS = 20000
MONTHS_OF_READINGS = 24    # months -> multiplies rows for utility_readings

def gen_citizens(path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['first_name','last_name','gender','date_of_birth','email','phone'])
        for _ in tqdm(range(N_CITIZENS), desc='citizens'):
            gender = random.choice(['M','F','O'])
            dob = fake.date_of_birth(tzinfo=None, minimum_age=18, maximum_age=90)
            w.writerow([fake.first_name(), fake.last_name(), gender, dob.isoformat(), fake.email(), fake.phone_number()])

def gen_addresses(path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['citizen_id','street','city','state','postal_code','latitude','longitude'])
        for _ in tqdm(range(N_ADDRESSES), desc='addresses'):
            # randomly link to some citizens (or leave null)
            citizen_id = random.randint(1, N_CITIZENS) if random.random() < 0.6 else ''
            # make coordinates inside an example bbox (change to your city if desired)
            lat = round(6.5244 + random.uniform(-0.1, 0.1), 6)   # example center Lagos ~6.5244
            lon = round(3.3792 + random.uniform(-0.1, 0.1), 6)   # example
            w.writerow([citizen_id, fake.street_address(), fake.city(), fake.state(), fake.postcode(), lat, lon])

def gen_facilities(path):
    types = ['hospital','school','park','police','fire_station','library','market']
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['name','facility_type','address_id','phone'])
        for _ in tqdm(range(N_FACILITIES), desc='facilities'):
            w.writerow([fake.company(), random.choice(types), random.randint(1, N_ADDRESSES), fake.phone_number()])

def gen_stops(path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['name','latitude','longitude'])
        for _ in tqdm(range(N_STOPS), desc='stops'):
            lat = round(6.5244 + random.uniform(-0.2, 0.2), 6)
            lon = round(3.3792 + random.uniform(-0.2, 0.2), 6)
            w.writerow([fake.street_name() + ' Stop', lat, lon])

def gen_routes(path, route_stops_path):
    with open(path, 'w', newline='', encoding='utf-8') as rf, \
         open(route_stops_path, 'w', newline='', encoding='utf-8') as rsf:
        rw = csv.writer(rf)
        rsw = csv.writer(rsf)
        rw.writerow(['name','transport_type','active'])
        rsw.writerow(['route_id','stop_id','stop_sequence'])
        for rid in range(1, N_ROUTES + 1):
            rw.writerow([f'Route {rid}', random.choice(['bus','tram','metro']), 1])
            stops_count = max(5, int(random.gauss(AVG_STOPS_PER_ROUTE, 5)))
            chosen = random.sample(range(1, N_STOPS + 1), min(stops_count, N_STOPS))
            seq = 1
            for s in chosen:
                rsw.writerow([rid, s, seq])
                seq += 1

def gen_events(path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['name','start_datetime','end_datetime','address_id','description'])
        for _ in tqdm(range(N_EVENTS), desc='events'):
            start = fake.date_time_between(start_date='-90d', end_date='+90d')
            end = start + timedelta(hours=random.randint(1, 48))
            w.writerow([fake.catch_phrase(), start.isoformat(), end.isoformat(), random.randint(1, N_ADDRESSES), fake.sentence(nb_words=8)])

def gen_accounts_and_readings(accounts_path, readings_path):
    with open(accounts_path, 'w', newline='', encoding='utf-8') as af, \
         open(readings_path, 'w', newline='', encoding='utf-8') as rf:
        aw = csv.writer(af)
        rw = csv.writer(rf)
        aw.writerow(['address_id','account_number','service_type'])
        rw.writerow(['account_id','reading_date','usage','cost'])
        # create accounts
        for acc in tqdm(range(1, N_ACCOUNTS + 1), desc='utility_accounts'):
            addr = random.randint(1, N_ADDRESSES)
            acno = f'ACC-{1000000 + acc}'
            st = random.choice(['water','electricity','gas'])
            aw.writerow([addr, acno, st])
            # generate monthly readings
            base_date = date.today().replace(day=1)
            for m in range(MONTHS_OF_READINGS):
                d = (base_date - timedelta(days=30*m))
                usage = round(abs(random.gauss(200 if st=='electricity' else 50, 30)), 3)
                cost = round(usage * (0.12 if st=='electricity' else 0.02), 2)
                rw.writerow([acc, d.isoformat(), usage, cost])

if __name__ == '__main__':
    gen_citizens(os.path.join(OUT, 'citizens.csv'))
    gen_addresses(os.path.join(OUT, 'addresses.csv'))
    gen_facilities(os.path.join(OUT, 'facilities.csv'))
    gen_stops(os.path.join(OUT, 'stops.csv'))
    gen_routes(os.path.join(OUT, 'routes.csv'), os.path.join(OUT, 'route_stops.csv'))
    gen_events(os.path.join(OUT, 'events.csv'))
    gen_accounts_and_readings(os.path.join(OUT, 'utility_accounts.csv'), os.path.join(OUT, 'utility_readings.csv'))
    print("Data generation complete in ./data")
