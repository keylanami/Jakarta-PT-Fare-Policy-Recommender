# Jakarta fare policy recommender v4 | Cell results

Saved outputs from [Fare_Policy_Recommender_v4.ipynb](Fare_Policy_Recommender_v4.ipynb) in notebook order. Cell numbers count from 1, including Markdown cells. Execution numbers match the saved notebook.

Expand the warning logs to read them in full. Tables retain the precision and any ellipses shown in the notebook.

[0. Parameters](#step-0)<br>
[1. Setup and modules](#step-1)<br>
[2. Reference tables (calendar, events, fares, scenarios)](#step-2)<br>
[3. Ingest and audit raw ridership](#step-3)<br>
[4. Outlier classification (manual)](#step-4)<br>
[5. Reconciliation with BPS monthly totals](#step-5)<br>
[6. Rolling-origin backtest (primary: latency 1, primary feature set)](#step-6)<br>
[7. Freeze the forecaster (development targets only)](#step-7)<br>
[8. Sensitivity backtests (latency, feature sets) — optional](#step-8)<br>
[9. Fare-policy decision (calibrate on development, evaluate out of sample)](#step-9)<br>
[10. Results tables (CSV + LaTeX for Section IV)](#step-10)<br>
[11. Final holdout (run once, after all choices are frozen)](#step-11)<br>

<a id="step-0"></a>

## 0. Parameters

### Cell 4 | In [40]

_No output recorded._

<a id="step-1"></a>

## 1. Setup and modules

### Cell 6 | In [41]

~~~text
BASE: c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4 | raw files: ['Jumlah Penumpang Angkutan Umum yang Terlayani per Hari Tahun 2023.csv', 'satudata_api_2024_2026.csv']
~~~

### Cell 7 | In [42] | src/ingest_ridership.py

~~~text
Overwriting src/ingest_ridership.py
~~~

### Cell 8 | In [43] | src/build_reference_tables.py

~~~text
Overwriting src/build_reference_tables.py
~~~

### Cell 9 | In [44] | src/forecast_backtest.py

~~~text
Overwriting src/forecast_backtest.py
~~~

### Cell 10 | In [45] | src/decision_pipeline.py

~~~text
Overwriting src/decision_pipeline.py
~~~

### Cell 11 | In [46] | src/report_results.py

~~~text
Overwriting src/report_results.py
~~~

### Cell 12 | In [47] | tests/test_leakage.py

~~~text
Overwriting tests/test_leakage.py
~~~

### Cell 13 | In [48]

_No output recorded._

<a id="step-2"></a>

## 2. Reference tables (calendar, events, fares, scenarios)

### Cell 15 | In [49]

~~~text
holidays 108 | calendar days 1461 | events 19 | MRT OD pairs 78 | non-monotonic pairs 0
      statistic  fare_rp
            min   3000.0
            p25   4000.0
         median   6000.0
mean_unweighted   6603.0
            p75   8750.0
            max  14000.0
      is_national_holiday  ...  pergub33_transjakarta
date                       ...                       
2023                   16  ...                      0
2024                   19  ...                      0
2025                   17  ...                    239
2026                   17  ...                    365

[4 rows x 6 columns]
~~~

<details>
<summary>Warnings and diagnostic output (11 lines)</summary>

~~~text
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4\src\build_reference_tables.py:216: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  cal["dow"] = cal["date"].dt.dayofweek  # 0=Mon
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\.venv\Lib\site-packages\IPython\utils\_process_win32.py:131: ResourceWarning: unclosed file <_io.BufferedWriter name=3>
  res = process_handler(cmd, _system_body)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\.venv\Lib\site-packages\IPython\utils\_process_win32.py:131: ResourceWarning: unclosed file <_io.BufferedReader name=4>
  res = process_handler(cmd, _system_body)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\.venv\Lib\site-packages\IPython\utils\_process_win32.py:131: ResourceWarning: unclosed file <_io.BufferedReader name=5>
  res = process_handler(cmd, _system_body)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
~~~

</details>

~~~text
leakage tests passed; {'transjakarta': 'rf_local'}
~~~

<a id="step-3"></a>

## 3. Ingest and audit raw ridership

### Cell 17 | In [50]

~~~text
legacy dates: 243
~~~

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>mode</th>
      <th>first_date</th>
      <th>last_date</th>
      <th>observed_days</th>
      <th>span_days</th>
      <th>missing_days</th>
      <th>gap_runs</th>
      <th>conflict_withheld_days</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>boat</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>1399</td>
      <td>1400</td>
      <td>1</td>
      <td>2023-07-31..2023-07-31(1d)</td>
      <td>0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>krl</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>1359</td>
      <td>1400</td>
      <td>41</td>
      <td>2023-03-01..2023-03-31(31d); 2023-07-21..2023-...</td>
      <td>0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>lrt_jakarta</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>1400</td>
      <td>1400</td>
      <td>0</td>
      <td></td>
      <td>0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>mrt_jakarta</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>1400</td>
      <td>1400</td>
      <td>0</td>
      <td></td>
      <td>0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>railink</td>
      <td>2023-01-01</td>
      <td>2023-02-28</td>
      <td>59</td>
      <td>59</td>
      <td>0</td>
      <td></td>
      <td>0</td>
    </tr>
    <tr>
      <th>5</th>
      <td>school_bus</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>1400</td>
      <td>1400</td>
      <td>0</td>
      <td></td>
      <td>0</td>
    </tr>
    <tr>
      <th>6</th>
      <td>transjakarta</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>1400</td>
      <td>1400</td>
      <td>0</td>
      <td></td>
      <td>0</td>
    </tr>
  </tbody>
</table>

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>source_file</th>
      <th>date_pattern</th>
      <th>count_pattern</th>
      <th>rows</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>empty</td>
      <td>empty</td>
      <td>62</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>iso_dash</td>
      <td>comma_thousands</td>
      <td>166</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>iso_dash</td>
      <td>empty</td>
      <td>4</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>iso_dash</td>
      <td>plain_digits</td>
      <td>1469</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>iso_space</td>
      <td>dot_thousands</td>
      <td>138</td>
    </tr>
    <tr>
      <th>5</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>iso_space</td>
      <td>empty</td>
      <td>17</td>
    </tr>
    <tr>
      <th>6</th>
      <td>Jumlah Penumpang Angkutan Umum yang Terlayani ...</td>
      <td>iso_space</td>
      <td>plain_digits</td>
      <td>699</td>
    </tr>
    <tr>
      <th>7</th>
      <td>satudata_api_2024_2026.csv</td>
      <td>iso_dash</td>
      <td>comma_thousands</td>
      <td>3</td>
    </tr>
    <tr>
      <th>8</th>
      <td>satudata_api_2024_2026.csv</td>
      <td>iso_dash</td>
      <td>plain_digits</td>
      <td>7546</td>
    </tr>
  </tbody>
</table>

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>metric</th>
      <th>value</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>legacy_dates</td>
      <td>243</td>
    </tr>
    <tr>
      <th>1</th>
      <td>reconstructed_dates_primary</td>
      <td>1400</td>
    </tr>
    <tr>
      <th>2</th>
      <td>in_both</td>
      <td>243</td>
    </tr>
    <tr>
      <th>3</th>
      <td>only_reconstructed</td>
      <td>1157</td>
    </tr>
    <tr>
      <th>4</th>
      <td>only_legacy</td>
      <td>0</td>
    </tr>
    <tr>
      <th>5</th>
      <td>rows_legacy_parser_would_drop_primary_modes</td>
      <td>366</td>
    </tr>
  </tbody>
</table>

~~~text
excluded rows: 1383 | conflict rows: 0 | outlier flags (primary modes): 130
~~~

<a id="step-4"></a>

## 4. Outlier classification (manual)

### Cell 19 | In [51]

~~~text
outlier_class
(not flagged)    8169
data_error        166
genuine_event      72
unexplained         8
fare_promo          2
Name: count, dtype: int64
~~~

<a id="step-5"></a>

## 5. Reconciliation with BPS monthly totals

### Cell 21 | In [52]

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>mode</th>
      <th>month</th>
      <th>days</th>
      <th>daily_sum</th>
      <th>passengers</th>
      <th>source_url</th>
      <th>diff_pct</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>33</th>
      <td>mrt_jakarta</td>
      <td>2024-02</td>
      <td>29</td>
      <td>2840510.0</td>
      <td>2595293</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>9.448529</td>
    </tr>
    <tr>
      <th>46</th>
      <td>mrt_jakarta</td>
      <td>2025-03</td>
      <td>31</td>
      <td>3078316.0</td>
      <td>3197089</td>
      <td>https://jakarta.bps.go.id/id/pressrelease/2025...</td>
      <td>-3.715036</td>
    </tr>
    <tr>
      <th>75</th>
      <td>transjakarta</td>
      <td>2024-11</td>
      <td>30</td>
      <td>32207257.0</td>
      <td>33332257</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2025...</td>
      <td>-3.375109</td>
    </tr>
    <tr>
      <th>36</th>
      <td>mrt_jakarta</td>
      <td>2024-05</td>
      <td>31</td>
      <td>3101157.0</td>
      <td>3175772</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>-2.349507</td>
    </tr>
    <tr>
      <th>37</th>
      <td>mrt_jakarta</td>
      <td>2024-06</td>
      <td>30</td>
      <td>3399812.0</td>
      <td>3474541</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>-2.150759</td>
    </tr>
    <tr>
      <th>6</th>
      <td>lrt_jakarta</td>
      <td>2024-08</td>
      <td>31</td>
      <td>128725.0</td>
      <td>129080</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>-0.275023</td>
    </tr>
    <tr>
      <th>3</th>
      <td>lrt_jakarta</td>
      <td>2024-05</td>
      <td>31</td>
      <td>96288.0</td>
      <td>96550</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>-0.271362</td>
    </tr>
    <tr>
      <th>4</th>
      <td>lrt_jakarta</td>
      <td>2024-06</td>
      <td>30</td>
      <td>102835.0</td>
      <td>102707</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>0.124626</td>
    </tr>
    <tr>
      <th>41</th>
      <td>mrt_jakarta</td>
      <td>2024-10</td>
      <td>31</td>
      <td>3865580.0</td>
      <td>3861153</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>0.114655</td>
    </tr>
    <tr>
      <th>8</th>
      <td>lrt_jakarta</td>
      <td>2024-10</td>
      <td>31</td>
      <td>101848.0</td>
      <td>101836</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>0.011784</td>
    </tr>
    <tr>
      <th>69</th>
      <td>transjakarta</td>
      <td>2024-05</td>
      <td>31</td>
      <td>32022325.0</td>
      <td>32021887</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>0.001368</td>
    </tr>
    <tr>
      <th>11</th>
      <td>lrt_jakarta</td>
      <td>2025-01</td>
      <td>31</td>
      <td>99328.0</td>
      <td>99328</td>
      <td>https://jakarta.bps.go.id/id/pressrelease/2025...</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>12</th>
      <td>lrt_jakarta</td>
      <td>2025-02</td>
      <td>28</td>
      <td>82925.0</td>
      <td>82925</td>
      <td>https://jakarta.bps.go.id/id/pressrelease/2025...</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>0</th>
      <td>lrt_jakarta</td>
      <td>2024-02</td>
      <td>29</td>
      <td>89934.0</td>
      <td>89934</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>1</th>
      <td>lrt_jakarta</td>
      <td>2024-03</td>
      <td>31</td>
      <td>92004.0</td>
      <td>92004</td>
      <td>https://jakarta.bps.go.id/en/pressrelease/2024...</td>
      <td>0.000000</td>
    </tr>
  </tbody>
</table>

<a id="step-6"></a>

## 6. Rolling-origin backtest (primary: latency 1, primary feature set)

### Cell 23 | In [53]

<details>
<summary>Warnings and diagnostic output (294 lines)</summary>

~~~text
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\forecast_backtest.py:66: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  d[f"dow{k}"] = (d["target_date"].dt.dayofweek == k).astype(int).values
~~~

</details>

<table border="1" class="dataframe">
  <thead>
    <tr>
      <th></th>
      <th colspan="7" halign="left">MAE</th>
      <th colspan="7" halign="left">MASE</th>
    </tr>
    <tr>
      <th>model</th>
      <th>gbr_local</th>
      <th>mean4</th>
      <th>naive</th>
      <th>rf_local</th>
      <th>rf_pooled</th>
      <th>ridge</th>
      <th>snaive</th>
      <th>gbr_local</th>
      <th>mean4</th>
      <th>naive</th>
      <th>rf_local</th>
      <th>rf_pooled</th>
      <th>ridge</th>
      <th>snaive</th>
    </tr>
    <tr>
      <th>mode</th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>lrt_jakarta</th>
      <td>496.474</td>
      <td>502.524</td>
      <td>884.588</td>
      <td>415.078</td>
      <td>420.977</td>
      <td>455.312</td>
      <td>578.757</td>
      <td>1.339</td>
      <td>1.357</td>
      <td>2.377</td>
      <td>1.120</td>
      <td>1.139</td>
      <td>1.224</td>
      <td>1.565</td>
    </tr>
    <tr>
      <th>mrt_jakarta</th>
      <td>12612.035</td>
      <td>16956.332</td>
      <td>48055.328</td>
      <td>12680.584</td>
      <td>12875.280</td>
      <td>14032.705</td>
      <td>18841.668</td>
      <td>0.880</td>
      <td>1.191</td>
      <td>3.368</td>
      <td>0.888</td>
      <td>0.902</td>
      <td>0.980</td>
      <td>1.324</td>
    </tr>
    <tr>
      <th>transjakarta</th>
      <td>73375.437</td>
      <td>108370.059</td>
      <td>370630.051</td>
      <td>69807.701</td>
      <td>66737.928</td>
      <td>72069.297</td>
      <td>107214.305</td>
      <td>0.842</td>
      <td>1.248</td>
      <td>4.210</td>
      <td>0.797</td>
      <td>0.764</td>
      <td>0.825</td>
      <td>1.242</td>
    </tr>
  </tbody>
</table>

<a id="step-7"></a>

## 7. Freeze the forecaster (development targets only)

### Cell 25 | In [54]

~~~text
{'lrt_jakarta': 'rf_local', 'mrt_jakarta': 'gbr_local', 'transjakarta': 'rf_pooled'}
~~~

<details>
<summary>Warnings and diagnostic output (3 lines)</summary>

~~~text
C:\Users\Asus\AppData\Local\Temp\ipykernel_4560\1204029065.py:2: ResourceWarning: unclosed file <_io.TextIOWrapper name='out/empirical/forecaster_selection.json' mode='w' encoding='cp1252'>
  json.dump(selection, open("out/empirical/forecaster_selection.json", "w"), indent=2)
ResourceWarning: Enable tracemalloc to get the object allocation traceback
~~~

</details>

<a id="step-8"></a>

## 8. Sensitivity backtests (latency, feature sets) — optional

### Cell 27 | In [55]

_No output recorded._

<a id="step-9"></a>

## 9. Fare-policy decision (calibrate on development, evaluate out of sample)

### Cell 29 | In [56]

<details>
<summary>Warnings and diagnostic output (4 lines)</summary>

~~~text
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
~~~

</details>

~~~text
weights: {'Q1': np.float64(0.3923824376221883), 'Q2': np.float64(0.4666317641425567), 'Q3': np.float64(0.14098579823525495)} {'status': 'AHP_GROUP', 'CR': np.float64(5.987011652725164e-11), 'n_experts': 4}
~~~

<details>
<summary>Warnings and diagnostic output (4528 lines)</summary>

~~~text
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:203: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  dtype = lambda d: np.where(d.dt.dayofweek == 6, "sun", np.where(d.dt.dayofweek == 5, "sat", "wkd"))
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
c:\Users\Asus\Jakarta-PT-Fare-Policy-Recommender\fare_v4/src\decision_pipeline.py:164: Pandas4Warning: Series.dt.dayofweek is deprecated and will be removed in a future version. Use Series.dt.day_of_week instead.
  wk = df["target_date"].dt.dayofweek.lt(5).to_numpy() & ~df["is_holiday"].to_numpy()
~~~

</details>

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>mode</th>
      <th>regime</th>
      <th>baseline</th>
      <th>status</th>
      <th>selected_rule_calibration</th>
      <th>oracle_rule_evaluation</th>
      <th>regret_evaluation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>lrt_jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>1</th>
      <td>lrt_jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>2</th>
      <td>lrt_jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>lrt_jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>lrt_jakarta</td>
      <td>reform_0.20</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>5</th>
      <td>lrt_jakarta</td>
      <td>reform_0.20</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>6</th>
      <td>mrt_jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>7</th>
      <td>mrt_jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>8</th>
      <td>mrt_jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>9</th>
      <td>mrt_jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>10</th>
      <td>mrt_jakarta</td>
      <td>reform_0.20</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>11</th>
      <td>mrt_jakarta</td>
      <td>reform_0.20</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>12</th>
      <td>transjakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>13</th>
      <td>transjakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>14</th>
      <td>transjakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>15</th>
      <td>transjakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>16</th>
      <td>transjakarta</td>
      <td>reform_0.20</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>17</th>
      <td>transjakarta</td>
      <td>reform_0.20</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
    </tr>
  </tbody>
</table>

<a id="step-10"></a>

## 10. Results tables (CSV + LaTeX for Section IV)

### Cell 31 | In [58]

#### T_burden.csv

~~~text

== T_burden.csv
~~~

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Mode</th>
      <th>Regime</th>
      <th>Baseline</th>
      <th>Rule</th>
      <th>Group</th>
      <th>Burden non-eligible (%)</th>
      <th>Burden eligible (%)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>A0</td>
      <td>B40</td>
      <td>18.427745</td>
      <td>18.427745</td>
    </tr>
    <tr>
      <th>1</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>A0</td>
      <td>M40</td>
      <td>9.451329</td>
      <td>9.451329</td>
    </tr>
    <tr>
      <th>2</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>A0</td>
      <td>T20</td>
      <td>2.831795</td>
      <td>2.831795</td>
    </tr>
    <tr>
      <th>3</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>A0</td>
      <td>B40</td>
      <td>18.427745</td>
      <td>18.427745</td>
    </tr>
    <tr>
      <th>4</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>A0</td>
      <td>M40</td>
      <td>9.451329</td>
      <td>9.451329</td>
    </tr>
    <tr>
      <th>5</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>A0</td>
      <td>T20</td>
      <td>2.831795</td>
      <td>2.831795</td>
    </tr>
    <tr>
      <th>6</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>A0</td>
      <td>B40</td>
      <td>18.427745</td>
      <td>18.427745</td>
    </tr>
    <tr>
      <th>7</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>A0</td>
      <td>M40</td>
      <td>9.451329</td>
      <td>9.451329</td>
    </tr>
    <tr>
      <th>8</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>A0</td>
      <td>T20</td>
      <td>2.831795</td>
      <td>2.831795</td>
    </tr>
    <tr>
      <th>9</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>A0</td>
      <td>B40</td>
      <td>18.427745</td>
      <td>18.427745</td>
    </tr>
    <tr>
      <th>10</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>A0</td>
      <td>M40</td>
      <td>9.451329</td>
      <td>9.451329</td>
    </tr>
    <tr>
      <th>11</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>A0</td>
      <td>T20</td>
      <td>2.831795</td>
      <td>2.831795</td>
    </tr>
  </tbody>
</table>

#### T_decision.csv

~~~text

== T_decision.csv
~~~

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Mode</th>
      <th>Regime</th>
      <th>Baseline</th>
      <th>Status</th>
      <th>Selected</th>
      <th>Oracle</th>
      <th>Regret</th>
      <th>Q1</th>
      <th>Q2</th>
      <th>Q3</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>LRT Jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>3</th>
      <td>LRT Jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>4</th>
      <td>LRT Jakarta</td>
      <td>reform_0.20</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>5</th>
      <td>LRT Jakarta</td>
      <td>reform_0.20</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>6</th>
      <td>MRT Jakarta</td>
      <td>current</td>
      <td>overall</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>7</th>
      <td>MRT Jakarta</td>
      <td>current</td>
      <td>daytype</td>
      <td>no admissible alternative to status quo</td>
      <td>A0</td>
      <td>A0</td>
      <td>NaN</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>8</th>
      <td>MRT Jakarta</td>
      <td>reform_0.10</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>9</th>
      <td>MRT Jakarta</td>
      <td>reform_0.10</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>10</th>
      <td>MRT Jakarta</td>
      <td>reform_0.20</td>
      <td>overall</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>11</th>
      <td>MRT Jakarta</td>
      <td>reform_0.20</td>
      <td>daytype</td>
      <td>ranked</td>
      <td>A0</td>
      <td>A0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
      <td>0.0</td>
    </tr>
  </tbody>
</table>

#### T_forecast_accuracy.csv

~~~text

== T_forecast_accuracy.csv
~~~

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Mode</th>
      <th>Period</th>
      <th>Model</th>
      <th>MAE</th>
      <th>MASE</th>
      <th>n</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>naive</td>
      <td>804.686813</td>
      <td>2.297770</td>
      <td>182</td>
    </tr>
    <tr>
      <th>1</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>snaive</td>
      <td>536.384615</td>
      <td>1.548489</td>
      <td>182</td>
    </tr>
    <tr>
      <th>2</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>mean4</td>
      <td>455.152473</td>
      <td>1.314455</td>
      <td>182</td>
    </tr>
    <tr>
      <th>3</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>ridge</td>
      <td>370.547299</td>
      <td>1.066139</td>
      <td>182</td>
    </tr>
    <tr>
      <th>4</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>rf_local</td>
      <td>350.522055</td>
      <td>1.015512</td>
      <td>182</td>
    </tr>
    <tr>
      <th>5</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>rf_pooled</td>
      <td>381.099632</td>
      <td>1.103972</td>
      <td>182</td>
    </tr>
    <tr>
      <th>6</th>
      <td>LRT Jakarta</td>
      <td>development</td>
      <td>gbr_local</td>
      <td>445.320585</td>
      <td>1.287884</td>
      <td>182</td>
    </tr>
    <tr>
      <th>7</th>
      <td>LRT Jakarta</td>
      <td>evaluation</td>
      <td>naive</td>
      <td>951.418478</td>
      <td>2.431448</td>
      <td>184</td>
    </tr>
    <tr>
      <th>8</th>
      <td>LRT Jakarta</td>
      <td>evaluation</td>
      <td>snaive</td>
      <td>613.364130</td>
      <td>1.567647</td>
      <td>184</td>
    </tr>
    <tr>
      <th>9</th>
      <td>LRT Jakarta</td>
      <td>evaluation</td>
      <td>mean4</td>
      <td>538.495924</td>
      <td>1.375337</td>
      <td>184</td>
    </tr>
    <tr>
      <th>10</th>
      <td>LRT Jakarta</td>
      <td>evaluation</td>
      <td>ridge</td>
      <td>528.463558</td>
      <td>1.357049</td>
      <td>184</td>
    </tr>
    <tr>
      <th>11</th>
      <td>LRT Jakarta</td>
      <td>evaluation</td>
      <td>rf_local</td>
      <td>470.171597</td>
      <td>1.203653</td>
      <td>184</td>
    </tr>
  </tbody>
</table>

#### T_forecaster_choice.csv

~~~text

== T_forecaster_choice.csv
~~~

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Mode</th>
      <th>Selected forecaster</th>
      <th>Development MASE</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>LRT Jakarta</td>
      <td>rf_local</td>
      <td>1.015512</td>
    </tr>
    <tr>
      <th>1</th>
      <td>MRT Jakarta</td>
      <td>gbr_local</td>
      <td>0.823773</td>
    </tr>
    <tr>
      <th>2</th>
      <td>TransJakarta</td>
      <td>rf_pooled</td>
      <td>0.823406</td>
    </tr>
  </tbody>
</table>

#### T_legacy_comparison.csv

~~~text

== T_legacy_comparison.csv
~~~

<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>Mode</th>
      <th>v4 days</th>
      <th>v4 first</th>
      <th>v4 last</th>
      <th>Legacy days</th>
      <th>Legacy days in 2023 recovered</th>
      <th>New 2023 days</th>
      <th>v4 current-law rule</th>
      <th>Legacy fare min</th>
      <th>Legacy fare max</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>LRT Jakarta</td>
      <td>1400</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>243</td>
      <td>243</td>
      <td>122</td>
      <td>A0</td>
      <td>0.000000</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>1</th>
      <td>MRT Jakarta</td>
      <td>1399</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>243</td>
      <td>243</td>
      <td>122</td>
      <td>A0</td>
      <td>-271.832738</td>
      <td>0.0</td>
    </tr>
    <tr>
      <th>2</th>
      <td>TransJakarta</td>
      <td>1235</td>
      <td>2023-01-01</td>
      <td>2026-10-31</td>
      <td>243</td>
      <td>201</td>
      <td>0</td>
      <td>A0</td>
      <td>0.000000</td>
      <td>0.0</td>
    </tr>
  </tbody>
</table>

<a id="step-11"></a>

## 11. Final holdout (run once, after all choices are frozen)

### Cell 33 | In [59]

~~~text
Holdout not run (RUN_HOLDOUT=False).
~~~
