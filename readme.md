# NetScut — Historical Software Archive

NetScut was originally launched in 1998 as a web-based collection of medical calculators and clinical reference tools.

This repository preserves the original Perl/CGI scripts for historical and educational purposes. These scripts are no longer used by the website, which is now preserved at:

https://netscut.templaro.com/index.html

Some components, particularly the anthropometric calculations, originated in an earlier FORTRAN project and were subsequently ported to Perl for web-based use.

## Archival status

The software is preserved primarily as a historical record of early web-based medical computing. The code, clinical assumptions, medical references, and implementation methods reflect the period in which the software was developed.

The calculators have not been validated against contemporary clinical standards and should not be used for clinical decision-making or patient care.

Some underlying computational methods may nevertheless be of interest for historical, educational, or software development purposes.

Earlier versions of the website are available at, for example: 

2001 Snapshot: [http://gucfm.georgetown.edu/welchjj/netscut](https://web.archive.org/web/20010728004909/http://gucfm.georgetown.edu/welchjj/netscut/)

## Programs and Modules

### Nutrition

- `growth.cgi`: Processes user form input and calculates anthropometric indices using the data in the `growth.pl` module.
- `growth.pl`: Contains data describing the height, weight, weight-for-length and head circumference reference curves.
- Please refer to [notes and acknowledgements(https://netscut.templaro.com/nutrition/growth_discussion.html#ack)] about these anthropometric programs.

### General Libraries

- `temporal.pl`: Routines dealing with time calculations and conversions.
- `peds.pl`: Routines frequently used in pediatrics.
- `forms-welchjj.pl`: Miscellaneous forms-related routines.
- `tables.pl`: The "pseudotable" routine — makes a table of fixed-width characters.

### PICU/Emergency

- `code_meds.cgi`: Processes and formats data returned from `codemeds.pl`.
- `codemeds.pl`: Defines code medication doses and drip rates based on patient age and weight.
- `airway.cgi`: Specifies the airway equipment required for a given age or weight.
- `airway_age.rc`: The data file for airway equipment by age.
- `airway_weight.rc`: The data file for airway equipment by weight.
- `peds_vitals.cgi`: Calculates a table given the normal vital signs for a patient of given age.
- `vitals.rc`: The data file used by `peds_vitals.cgi`.

### Neonatology

- `respigam.cgi`: Calculates the dosage of respigam and recommends an infusion protocol.

### Heme-Onc

- `iv_iron.cgi`: Calculates the dosage of IV iron required to correct a given hematocrit.
- `ivig.cgi`: Calculates the dosage and infusion protocol for IV Ig.

### Utility

- `listing.cgi`: Provides a listing of source code.
- `cgi-lib.pl`: Third-party Perl CGI library written by Steven E. Brenner; not an original NetScut component.
