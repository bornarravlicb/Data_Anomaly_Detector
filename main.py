import subprocess
import sys
from utils.utils import init_db, load_csv_to_sqlite, save_anomalies_to_sqlite, query_anomalies

def main():
    dataset = sys.argv[1]
    init_db()
    load_csv_to_sqlite(dataset)
    subprocess.run(['Rscript', 'detect.R', dataset, 'anomalies.csv'])
    save_anomalies_to_sqlite('anomalies.csv')
    results = query_anomalies()
    print(results)

if __name__ == '__main__':
    main()
