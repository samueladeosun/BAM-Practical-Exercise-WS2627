Data for the BAM Numerics projects, winter term 2026/27.

routes.dat, airports.dat
    OpenFlights, https://openflights.org/data.php (files from https://github.com/jpatokal/openflights, folder data).
    Open Database License (https://opendatacommons.org/licenses/odbl/1-0/). Routes of June 2014, no longer updated.

co2_mm_mlo_datahub.csv
    Monthly mean CO2 at Mauna Loa, NOAA Global Monitoring Laboratory (https://gml.noaa.gov/ccgg/trends/data.html),
    in the form distributed by datahub.io (https://github.com/datasets/co2-ppm, file data/co2-mm-mlo.csv).
    Values from March 1958 to October 2026.

noise200.csv
    A common vector of 200 independent standard normal draws for Topic 3.
    Generated with numpy.random.default_rng(2027).standard_normal(200).
    Multiply this vector by the noise standard deviation in the handout.

text160.csv
    Synthetic 160 by 160 intensity matrix for Topic 3. Entries run from 0 to
    255. Divide by 255 to work on [0,1]. The starter helper does this for you.
    Generated for the course from a text pattern in DejaVu Sans.

The boarding-school series is printed in the handout. Its source is the
in_bed column of influenza_england_1978_school in the R package outbreaks.
https://www.reconverse.org/outbreaks/reference/influenza_england_1978_school.html
