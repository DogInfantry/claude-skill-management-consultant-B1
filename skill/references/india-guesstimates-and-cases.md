# India: Numbers, Guesstimates and Cases

Benchmarks with dates, five worked estimates and ten short cases set in India. Sector detail: `india-sector-primers.md`. Business groups: `india-corporate-houses.md`.

Units: 1 lakh (L) = 100,000. 1 crore (cr) = 10,000,000. ₹1 lakh crore = ₹1 trillion.

## Contents
- [Benchmark numbers](#benchmark-numbers)
- [Using the numbers well](#using-the-numbers-well)
- [Worked estimates](#worked-estimates) (G1-G5)
- [Cases](#cases) (1-10)

## Benchmark numbers

Published figures, rounded for estimating. Check the latest release before using one with a client.

| Quantity | Use | Basis |
|---|---|---|
| Population | 142 cr | Official projection for 2026, built on the 2011 census |
| Urban share | 36% | Between 31.8% (2011) and 38.2% (2036 projection) |
| Under 15 | 24% | Falling from 30.9% (2011) to 20.1% (2036 projection) |
| People per household | 4.4 (urban 4, rural 4.6) | Working assumption, slowly falling |
| Households | 32 cr | 142 cr ÷ 4.4 |
| Nominal GDP | ₹346 lakh cr | FY2025-26, provisional; revised slightly since |
| GDP per person | about ₹2.4 lakh a year | Derived |
| People in work | 61.6 cr | Labour force survey, 2025 |
| Share working in agriculture | 43% | Same survey |
| Share working in manufacturing | 12% | Same survey |
| Monthly spending per person | rural ₹4,122, urban ₹6,996 | Household spending survey, 2023-24 |
| Food share of spending | rural 47%, urban 40% | Same survey |
| Mobile connections | 131 cr | Regulator, August 2026. Connections, not people |
| Mobile connections per 100 people | urban 145, rural 60 | Regulator, mid-2026 |
| Broadband connections | 110 cr | Regulator, August 2026 |
| Two-wheelers sold | 2.17 cr a year | Industry body, FY2025-26, sales to dealers |
| Cars, vans and SUVs sold | 46.4 L a year | Same |
| Three-wheelers sold | 8.4 L a year | Same |
| Commercial vehicles sold | 10.8 L a year | Same |

```calc
Households: 142cr ÷ 4.4 ≈ 32cr
GDP per person: 346 × 1L × 1cr ÷ 142cr ≈ 2.4L
Mobile connections: 75.9cr + 55.3cr = 131.2cr
Two-wheelers sold per car: 2.17cr ÷ 46.4L = 4.7
```

## Using the numbers well

- **Pick one set and keep it.** Say at the start, "I will use 142 crore people and 32 crore households." If the interviewer gives a number, switch to it everywhere.
- **Connections are not people.** Urban India has 145 connections per 100 people because many carry two SIMs.
- **Averages hide India.** Split by urban and rural, or by income, whenever behaviour differs. A simple income split is top 10%, middle 40%, lower 50%.
- **Say which money figure you mean.** Sales value, tax-inclusive price and platform order value are three different numbers.
- **Watch lakh and crore conversions.** Write the zeros once. Most tenfold errors start here.

---

## Worked estimates

Inputs are `[ILLUSTRATIVE]` unless they come from the table above.

### G1. Pressure cookers sold in a year
**Method.** Stock in use ÷ life, plus new homes.
```calc
Homes with a cooker: 32cr × 75% = 24cr
Cookers in use at 1.5 each: 24cr × 1.5 = 36cr
Replaced every 12 years: 36cr ÷ 12 = 3cr
New homes buying a first cooker: 32cr × 1.5% × 75% = 36L
Sold a year: 3cr + 36L = 3.36cr
Value at ₹1,300: 3.36cr × 1,300 = 4,368cr
```
**Check.** About one cooker per ten homes a year.
**Slip.** Forgetting that replacement, not growth, is 90% of sales.

### G2. Clay lamps bought for one Diwali in a city of one crore
**Method.** Homes × share buying clay lamps × number.
```calc
Homes that celebrate: 1cr ÷ 4 × 80% = 20L
Buy clay lamps: 20L × 65% = 13L
Lamps at 20 per home: 13L × 20 = 2.6cr
Shops, offices and temples add 10%: 2.6cr × 1.1 = 2.86cr
Potters needed at 1,000 a day for 60 days: 2.86cr ÷ 60,000 ≈ 477
```
**Check.** Roughly 480 potters working two months. Believable for a city that also buys from nearby villages.
**Slip.** Using people instead of homes.

### G3. Paper used by a state's trial courts in a year
**Method.** Hearings × pages.
```calc
Hearings a year: 1,200 × 45 × 240 = 1.296cr
Pages per hearing, 6 pages in 3 copies: 6 × 3 = 18
Pages: 1.296cr × 18 = 23.328cr
Reams of 500: 23.328cr ÷ 500 ≈ 4.67L
Cost at ₹280 a ream: 4.67L × 280 ≈ 13.1cr
```
**So what.** Paper is a small part of a court's cost. The case for electronic filing rests on time and lost files, not on paper.

### G4. Idlis served in a day at one busy Chennai breakfast place
**Method.** Find the slowest step.
```calc
Kitchen an hour: 4 steamers × 48 × 5 = 960
Counter an hour: 2 tills × 90 orders × 2.5 = 450
Four morning hours at the counter's limit: 4 × 450 = 1,800
Six quieter hours at 35%: 6 × 450 × 35% = 945
Idlis a day: 1,800 + 945 = 2,745
```
**So what.** The kitchen could cook twice as many. A third till, or ordering by phone, is worth more than another steamer.

### G5. Trucks of mangoes leaving a coastal district per day in season
**Method.** Area → yield → crates → trucks.
```calc
Harvest: 65,000 × 2.5 = 1,62,500 tonnes
Leaves the district fresh: 1,62,500 × 60% = 97,500 tonnes
Crates of 20 kg: 97,500 × 1,000 ÷ 20 = 48.75L
Trucks at 450 crates: 48.75L ÷ 450 ≈ 10,833
Trucks a day over 60 days: 10,833 ÷ 60 ≈ 181
```
**So what.** The peak will be well above 181, because fruit ripens together. Plan packing sheds for the peak fortnight.

---

## Cases

### 1. Handloom cooperative
**Prompt.** A weavers' cooperative earns ₹150 a saree selling to traders. Should it sell online?
**Data.** It makes 12,000 sarees a year. Trader price ₹3,000. Online price ₹5,200. Yarn ₹900, wages ₹1,500, overhead ₹450. Online adds 18% platform fee, ₹180 shipping, ₹500 marketing and ₹56 for returns.
```calc
Through traders: 3,000 − 900 − 1,500 − 450 = 150
Online: 5,200 − 900 − 1,500 − 450 − 5,200 × 18% − 180 − 500 − 56 = 678
Online after paying weavers ₹350 more: 678 − 350 = 328
Yearly gain from moving 2,400 sarees: 2,400 × (328 − 150) = 4.272L
```
**Answer.** Yes, for about a fifth of output. Share the gain with weavers first, because skilled hands are what limits growth. Keep traders for volume and steady cash.
**Trap.** Comparing prices (₹5,200 with ₹3,000) without the new costs, or forgetting that online buyers pay later and return more.

### 2. Village milk coolers
**Prompt.** A dairy cooperative loses 3.2% of its milk to souring. Should it put coolers in all 60 collection villages?
**Data.** 1.8 lakh litres a day at ₹38. Coolers cost ₹9 lakh each and ₹18,000 a month to run, and cut losses to 0.8%. 22 villages supply 70% of the milk.
```calc
Milk saved a year: 1.8L × 2.4% × 38 × 365 = 5.99cr
All 60 villages, payback in years: 60 × 9L ÷ (5.99cr − 60 × 18k × 12) = 1.15
Largest 22, payback: 22 × 9L ÷ (5.99cr × 70% − 22 × 18k × 12) = 0.53
Other 38, payback: 38 × 9L ÷ (5.99cr × 30% − 38 × 18k × 12) = 3.5
```
**Answer.** Start with the largest 22, which pay back in about six months. For the rest, try collecting twice a day or one cooler shared by three villages.
**Trap.** Approving all 60 because the average looks good. It hides 38 weak investments.

### 3. Glasses at the chemist
**Prompt.** A company wants to sell affordable glasses in small towns through chemists' shops. Do the numbers work?
**Data.** A visiting optometrist costs ₹2,500 a day and tests 22 people. 60% buy at ₹650. Glasses cost ₹190. The chemist keeps 20%.
```calc
Earned per buyer: 650 − 190 − 650 × 20% = 330
Profit a day: 22 × 60% × 330 − 2,500 = 1,856
Tests a day to break even: 2,500 ÷ (60% × 330) = 12.6
Profit a year for one optometrist: 1,856 × 250 = 4.64L
```
**Answer.** Yes, as a weekly visit to five towns per optometrist. The risk is demand after the first few months, since people replace glasses every two or three years. Rotate towns once tests drop below 15 a day.
**Trap.** Opening shops. A small town cannot fill one all week.

### 4. Sharing tractors
**Prompt.** A platform lets farmers rent out tractors by the hour. Owners sign up, then many leave. Why?
**Data.** ₹900 an hour. Fuel ₹300, driver ₹150, platform fee 12%. Loan payments are ₹1.9 lakh a year. The local ploughing season is 70 days of 8 hours.
```calc
Owner keeps per hour: 900 − 300 − 150 − 900 × 12% = 342
Hours needed to cover the loan: 1.9L ÷ 342 = 556
Hours available in the season: 70 × 8 = 560
Extra hours from a second region: 45 × 6 = 270
```
**Answer.** An owner has to be hired for every hour of the season just to pay the loan. Move tractors between regions with different sowing dates, and add attachments for harvesting and hauling. Recruit owners who already use the tractor on their own land, since rental income is then extra.
**Trap.** Cutting the platform fee. Even at zero, owners would need 422 hours.

### 5. Water by tanker
**Prompt.** A city spends heavily on water tankers for areas with poor supply. What would you look at?
**Data.** 900 trips a day, 5,000 litres each, ₹800 a trip. The network supplies 12 crore litres a day and loses 38% to leaks. Repairs that stop a tenth of the leaks cost ₹14 crore.
```calc
Tanker cost a year: 900 × 800 × 365 = 26.28cr
Water by tanker a day: 900 × 5,000 = 45L
Water leaked a day: 12cr × 38% = 4.56cr
A tenth of the leaks: 4.56cr × 10% = 45.6L
Repair payback in years: 14cr ÷ 26.28cr = 0.53
```
**Answer.** Fixing a tenth of the leaks yields as much water as every tanker. Start with leaks upstream of the areas tankers serve, so the saved water reaches them. Keep tankers until pressure is proven there, then reduce trips.
**Trap.** Assuming saved water reaches the right homes by itself. Expect resistance from those who earn from tankers.

### 6. Sweets that travel
**Prompt.** A famous sweet shop chain wants a packaged range sold nationwide. Its fresh sweets last 5 days. What do you advise?
**Data.** Packaged: ₹520 a kg, retailers keep 28%, making and packing ₹335, 2% waste. Launch advertising ₹6 crore a year. A gift box of the same sweets sells at ₹800 a kg.
```calc
Earned per kg, everyday pack: 520 × 72% − 335 ÷ 98% = 32.6
Kilograms to cover advertising: 6cr ÷ 32.6 ≈ 18.4L
Earned per kg, gift box: 800 × 72% − 335 ÷ 98% = 234.2
Kilograms to cover advertising with gift boxes: 6cr ÷ 234.2 ≈ 2.56L
```
**Answer.** Launch as a festival gift, not as an everyday snack. The brand is worth paying for when the sweets are given to someone else. Sell from September to January, through airports, offices and online.
**Trap.** Chasing national shelf space with a product that earns ₹33 a kilogram.

### 7. The fastener exporter
**Prompt.** A bolt and screw exporter with ₹48 crore in sales makes a profit but is always short of cash. Why?
**Data.** Customers pay in 95 days. Stock covers 70 days. Suppliers are paid in 40. Borrowing costs 11%. Profit ₹2.4 crore.
```calc
Days of cash tied up: 95 + 70 − 40 = 125
Cash tied up, using sales as a guide: 48cr × 125 ÷ 365 ≈ 16.44cr
Interest a year: 16.44cr × 11% ≈ 1.81cr
Cash released at 85 days: 48cr × 40 ÷ 365 ≈ 5.26cr
Interest saved: 5.26cr × 11% ≈ 0.58cr
```
**Answer.** The business funds its customers. Cutting 40 days would lift profit by about a quarter before any discount. Offer 1% off for payment in 45 days, but only to the slowest payers, since giving it to everyone would cost almost as much as it saves. Sell the largest export invoices to a bank, and stop stocking slow sizes.
**Trap.** Stretching small suppliers. The law limits how long small firms can be made to wait, and they are the weakest link.

### 8. Rooms in a temple town
**Prompt.** A guesthouse chain in a pilgrimage town charges ₹1,800 all year. It turns people away on festival days. Raise prices?
**Data.** 120 rooms. 90 festival days, always full. At ₹2,700 it would be 95% full.
```calc
Festival income today: 90 × 120 × 1,800 = 1.944cr
At ₹2,700: 90 × 120 × 95% × 2,700 = 2.7702cr
Keeping 30 rooms at ₹1,800: 90 × (90 × 95% × 2,700 + 30 × 1,800) = 2.56365cr
Cost of keeping 30 rooms cheap: 2.7702cr − 2.56365cr ≈ 20.7L
```
**Answer.** Raise most rooms to ₹2,700 and hold a quarter at the old price, booked early by families. That gives up ₹21 lakh to protect the goodwill of a town that lives on pilgrims.
**Trap.** Ignoring how a price jump on holy days will be reported.

### 9. A hostel for garment workers
**Prompt.** A garment factory loses 7% of its 2,000 workers every month. Would a 400-bed hostel pay for itself?
**Data.** Replacing a worker costs ₹14,000. A bed costs ₹2,800 a month and workers would pay ₹1,000. Residents would leave at 2% a month and miss 3% fewer days. A worker-day is worth ₹1,100 over 300 days.
```calc
Hostel cost a year: 400 × (2,800 − 1,000) × 12 = 86.4L
Saved on replacements: 400 × 5% × 12 × 14,000 = 33.6L
Saved on absence: 400 × 3% × 300 × 1,100 = 39.6L
Shortfall: 86.4L − 33.6L − 39.6L = 13.2L
Monthly rent that breaks even: 1,000 + 13.2L ÷ 400 ÷ 12 = 1,275
```
**Answer.** Almost. It breaks even at ₹1,275 a month. Rent an existing building for 100 women first and see whether the 2% holds. Buyers who audit working conditions may value it too.
**Trap.** Counting all 2,000 workers' turnover as savings from 400 beds.

### 10. Credit for corner shops
**Prompt.** A lender gives corner shops 14-day loans of ₹25,000 to buy stock. It makes 40 lakh loans a year, about ₹10,000 crore in total, charges 1.1% a loan and earned only ₹3.8 crore last year. The board wants ₹14 crore in the second year from now. The sales head plans to double the number of loans. What should the lender do?

**Data.** Money costs 11% a year. Each loan costs ₹35 to handle. There are almost no fixed costs.

| Shop's order history with its distributor | Loans a year | Lent and never repaid |
|---|---|---|
| Over 12 months (established) | 20 lakh | 0.2% |
| 3 to 12 months (middle) | 12 lakh | 0.5% |
| Under 3 months (new) | 8 lakh | 1.25% |

- **Where new customers come from.** Doubling would come mostly from new shops.
- **Turnover.** A quarter of established loans go each year as shops close or switch. New shops that repay well replace them. Assume the middle group stays at 12 lakh.
- **Order data.** 60% of new loans go to shops whose distributor will share daily orders. Their loss rate is 0.8%. They would supply 4 lakh established loans a year.
- **Smaller first loan.** New shops started at ₹10,000 had the same loss rate and became established just as often.
- **Price test.** At 1.2%, 10% of middle shops left. Losses did not change. At 1.25%, a fifth of established shops left.
- **Bank line.** ₹500 crore today. Loans outstanding rise by 25% above average for two months around the festivals.

**Structure.** Profit per loan by group. What new shops are worth later, not only today. Then the mix in two years, and whether the bank line can carry it.
```calc
Profit before losses, per loan: 25,000 × 1.1% − 25,000 × 11% × 14 ÷ 365 − 35 = 134.5
Established, per loan: 134.5 − 25,000 × 0.2% = 84.5
Middle, per loan: 134.5 − 25,000 × 0.5% = 9.5
New, per loan: 134.5 − 25,000 × 1.25% = −178
Profit today, ₹ crore: (20 × 84.5 + 12 × 9.5 − 8 × 178) ÷ 100 = 3.8
Established loans in two years if new lending stops, lakh: 20 × 75% × 75% = 11.25
Profit then, ₹ crore: (11.25 × 84.5 + 12 × 9.5) ÷ 100 = 10.6
Loans to new shops with order data, lakh: 8 × 60% = 4.8
Profit per ₹10,000 first loan: 110 − 42.2 − 35 − 80 = −47.2
Established loans in two years, lakh: (20 × 75% + 4) × 75% + 4 = 18.25
Profit in two years, ₹ crore: (18.25 × 84.5 + 12 × 9.5 − 4.8 × 47.2) ÷ 100 = 14.3
Middle group at 1.2%, per loan: 9.5 + 25 = 34.5
Extra from that, ₹ crore: (12 × 90% × 34.5 − 12 × 9.5) ÷ 100 = 2.6
```
**Bring out before the close.** What happens to established shops if new lending stops? If they propose stopping it, ask where next year's good customers come from.

**Late change.** After their first plan, say: "The bank is cutting our line to ₹330 crore."
```calc
Average outstanding, ₹ crore: (18.25 + 10.8) × 1L × 25,000 × 14 ÷ 365 ÷ 1cr + 4.8 × 1L × 10,000 × 14 ÷ 365 ÷ 1cr = 297.0
At the festivals: 297.0 × 1.25 = 371.3
Above the line: 371.3 − 330 = 41.3
Loans to refuse over two months, lakh: 41.3 × 1cr ÷ 25,000 × 61 ÷ 14 ÷ 1L = 0.72
Cost if the middle group waits, ₹ crore: 0.72 × 34.5 ÷ 100 = 0.25
```
The average fits and the festival peak does not. Ration the middle group for those two months. It earns less than half as much per loan as established shops, and new shops are needed for later years.

**Answer.** Do not double. Lend to new shops only with order data, and start them at ₹10,000. Accept a small loss on them, because they replace the established shops that leave. Raise the middle group to 1.2% and leave established shops alone. That gives about ₹14.3 crore, or nearly ₹17 crore with the price change. At the festivals, serve established and new shops first. Review losses and the number of shops moving up every month.

**Trap.** Growing volume to "spread fixed costs". There are almost none to spread. The opposite trap is stopping all loss-making loans, which looks right for a year and then runs out of customers.
