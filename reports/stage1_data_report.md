# Stage 1 Data Report — MovieLens 1M

**Analysis date:** 2026-12-27
**Source files:** `data/raw/ml-1m/ratings.dat`, `movies.dat`, and `users.dat`
**Method:** Loaded the raw files with the project ingestion functions, applied the current preprocessing functions, and ran the project validation functions. Counts below are measured from the files in this workspace.

## 1. Dataset source and description

This is the MovieLens 1M dataset distributed by GroupLens Research at the
University of Minnesota. The local `data/raw/ml-1m/README` describes 1,000,209
anonymous, whole-star ratings from 6,040 users for 3,883 movies. Ratings contain
user ID, movie ID, rating, and a Unix timestamp; movie metadata contains movie
ID, title, and pipe-separated genres; user metadata contains user ID, gender,
age group, occupation code, and ZIP code.

The dataset README requests citation of:

> F. Maxwell Harper and Joseph A. Konstan. 2015. “The MovieLens Datasets:
> History and Context.” *ACM Transactions on Interactive Intelligent Systems*
> 5, 4, Article 19. DOI: <https://doi.org/10.1145/2827872>.

## 2. Dataset dimensions before and after cleaning

Dimensions are rows × columns. The cleaned movie table gains `release_year` and
`genre_list`; the other tables retain their raw columns. The row counts in the
existing Parquet outputs match the measured cleaned row counts.

| Dataset | Before cleaning | After cleaning | Rows removed |
|---|---:|---:|---:|
| Ratings | 1,000,209 × 4 | 1,000,209 × 4 | 0 |
| Movies | 3,883 × 3 | 3,883 × 5 | 0 |
| Users | 6,040 × 5 | 6,040 × 5 | 0 |

## 3. Missing-value analysis

No parsed null values were present in the raw required fields. No rows were
removed for missing required values.

| Dataset | Missing cells before | Missing cells after | Rows removed for missing required values |
|---|---:|---:|---:|
| Ratings | 0 | 0 | 0 |
| Movies | 0 | 0 | 0 |
| Users | 0 | 0 | 0 |

## 4. Duplicate analysis

There were no exact duplicate rows in any raw table. The ratings table also had
no repeated `(user_id, movie_id)` pairs. Movie IDs and user IDs were unique, so
the metadata key-deduplication steps removed no rows.

| Check | Duplicate rows found before cleaning | Rows removed |
|---|---:|---:|
| Exact rating rows | 0 | 0 |
| Exact movie rows | 0 | 0 |
| Exact user rows | 0 | 0 |
| Repeated rating user/movie pairs | 0 | 0 |
| Repeated movie IDs | 0 | 0 |
| Repeated user IDs | 0 | 0 |

## 5. Rating distribution

All 1,000,209 ratings are whole-star values in the expected range of 1–5. The
mean rating is **3.582**.

| Rating | Count | Share |
|---:|---:|---:|
| 1 | 56,174 | 5.62% |
| 2 | 107,557 | 10.75% |
| 3 | 261,197 | 26.11% |
| 4 | 348,971 | 34.89% |
| 5 | 226,310 | 22.63% |

## 6. Genre distribution

Counts below are catalog movie counts for each genre. Movies may have multiple
genres, so percentages use 3,883 movies as the denominator and are not
mutually exclusive. The 3,883 movies have 6,408 genre assignments across the
18 listed genres.

| Genre | Movies | Share of catalog |
|---|---:|---:|
| Drama | 1,603 | 41.28% |
| Comedy | 1,200 | 30.90% |
| Action | 503 | 12.95% |
| Thriller | 492 | 12.67% |
| Romance | 471 | 12.13% |
| Horror | 343 | 8.83% |
| Adventure | 283 | 7.29% |
| Sci-Fi | 276 | 7.11% |
| Children's | 251 | 6.46% |
| Crime | 211 | 5.43% |
| War | 143 | 3.68% |
| Documentary | 127 | 3.27% |
| Musical | 114 | 2.94% |
| Mystery | 106 | 2.73% |
| Animation | 105 | 2.70% |
| Fantasy | 68 | 1.75% |
| Western | 68 | 1.75% |
| Film-Noir | 44 | 1.13% |

## 7. User activity analysis

All **6,040** users have ratings; each has at least 20, consistent with the
dataset documentation. Activity is right-skewed: the average is **165.60**
ratings per user, while the median is **96**.

| Measure | Ratings per user |
|---|---:|
| Minimum | 20 |
| 25th percentile | 44 |
| Median | 96 |
| 75th percentile | 208 |
| 90th percentile | 400 |
| 95th percentile | 556 |
| Maximum | 2,314 |

The ratings cover all 6,040 users and 3,706 distinct movies.

## 8. Movie release-year analysis

Release years were extracted from the four-digit year at the end of each
movie title. A year was parsed for all **3,883** movies; none were unparsed.
The years range from **1919 to 2000**.

| Release decade | Movies |
|---|---:|
| 1910s | 3 |
| 1920s | 34 |
| 1930s | 77 |
| 1940s | 126 |
| 1950s | 168 |
| 1960s | 191 |
| 1970s | 247 |
| 1980s | 598 |
| 1990s | 2,283 |
| 2000s | 156 |

The 1990s are the largest represented decade. The 156 titles in the 2000s are
all from 2000, the maximum year represented in this dataset.

## 9. Data validation results

**Passed** using the repository validation functions on the cleaned data:

- Ratings contain the required columns, non-null required values, and ratings
  in the inclusive 1–5 range.
- Movie IDs and user IDs are unique; movie titles are present.
- User ages are within the validator's accepted 1–100 range.
- Every rating's user ID and movie ID refers to a row in the cleaned user and
  movie tables, respectively; no orphan references were found.

The raw data also had no non-positive user or movie IDs. Timestamps converted
from Unix seconds to UTC datetimes without producing missing values.

## 10. Data quality issues and decisions

No missing required values, duplicate rows or keys, out-of-range ratings,
non-positive IDs, or broken rating-to-metadata references were found. No rows
needed to be removed for these issues. User demographic data is voluntarily
provided and, as the dataset README notes, is not independently verified.

### Cleaning-operation counts

“Before” and “After” are row counts at the operation boundary. The table
reports actual measured counts; a zero indicates that the operation was
applied but found no rows to remove.

| Operation | Before | After | Rows removed |
|---|---:|---:|---:|
| Exact duplicate removal — ratings (full rows) | 1,000,209 | 1,000,209 | 0 |
| Missing-value handling — ratings required fields | 1,000,209 | 1,000,209 | 0 |
| Invalid rating handling — values outside 1–5 | 1,000,209 | 1,000,209 | 0 |
| Invalid ID handling — non-positive user/movie IDs | 1,000,209 | 1,000,209 | 0 |
| Movie metadata key deduplication — `movie_id` | 3,883 | 3,883 | 0 |
| Movie metadata missing-value handling — required fields | 3,883 | 3,883 | 0 |
| User metadata key deduplication — `user_id` | 6,040 | 6,040 | 0 |
| User metadata missing-value handling — required fields | 6,040 | 6,040 | 0 |

The preprocessing retains the source tables, converts rating timestamps from
Unix seconds to UTC, trims movie titles, and derives `release_year` and
`genre_list` from movie metadata. It does not alter the original genre string.
Raw input files remain unchanged; cleaned tables are stored as Parquet in
`data/processed/`.