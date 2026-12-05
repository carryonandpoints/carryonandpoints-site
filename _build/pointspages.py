# Points guides. Run from build.py via exec(), so it shares its names.
CARDS_BODY = '''
<p>Most US airlines now charge about <b>$45 each way</b> for your first checked bag. One round trip with one bag is $90. For two people it is $180. Every big US airline sells a credit card that waives that fee, and the card's yearly fee is often less than one family trip's bag fees.</p>
<p class="note"><span>The honest first step: if everything fits in a carry-on, you do not need one of these cards for bags. Check your bag in the <a href="/#checker">bag checker</a> first. These cards earn their fee when you check bags: family trips, ski trips, long stays.</span></p>

<h2>The cheapest card on each airline that waives the first bag</h2>
<div class="tbl"><table>
<thead><tr><th>Airline</th><th>Card</th><th>Yearly fee</th><th>Who flies with a free first bag</th></tr></thead>
<tbody>
<tr><td><a href="/airlines/delta">Delta</a></td><td>Delta SkyMiles Gold (Amex)</td><td>$0 the first year, then $150</td><td>You and up to 8 companions on the same booking. Since June 2026 you also get a second bag free on domestic Delta flights.</td></tr>
<tr><td><a href="/airlines/united-airlines">United</a></td><td>United Explorer (Chase)</td><td>$0 the first year, then $150</td><td>You and 1 companion. Pay for the ticket with the card.</td></tr>
<tr><td><a href="/airlines/american-airlines">American</a></td><td>Citi AAdvantage Platinum Select</td><td>$0 the first year, then $99</td><td>You and up to 4 companions, on domestic American trips.</td></tr>
<tr><td><a href="/airlines/southwest">Southwest</a></td><td>Southwest Rapid Rewards Plus (Chase)</td><td>$99</td><td>You and up to 8 others on the booking.</td></tr>
<tr><td><a href="/airlines/alaska-airlines">Alaska and Hawaiian</a></td><td>Atmos Rewards Ascent (Bank of America)</td><td>$95</td><td>You and up to 6 guests on the booking. Pay for the ticket with the card.</td></tr>
<tr><td><a href="/airlines/jetblue">JetBlue</a></td><td>JetBlue Plus (Barclays)</td><td>$99</td><td>You and up to 3 companions, on JetBlue-operated flights.</td></tr>
</tbody></table></div>
<p class="small">Fees and benefits as reported in December 2026. Card terms change often, so confirm on the card issuer's own page before you apply.</p>

<h2>Does the card pay for itself? Do this sum</h2>
<p>Take the card's yearly fee and divide it by <b>$90</b>, the bag fees on one round trip for one person. That tells you how many round-trip bags it takes to break even.</p>
<ul>
<li><b>A $150 card</b> breaks even after about 2 round-trip bags a year. One trip for two people with a bag each does it.</li>
<li><b>A $99 card</b> breaks even after about 1 round-trip bag a year, plus a little.</li>
<li><b>Travelling as a family</b> on one booking? Most of these cards cover companions too, so one trip can cover the fee several times over.</li>
</ul>
<p>If you check a bag less than once a year, skip the card and pay the fee when you need to. Cards like these usually come with sign-up bonuses and other perks, but judge them on what you will actually use.</p>

<h2>Three catches people miss</h2>
<ul>
<li><b>Your frequent flyer number has to be on the booking.</b> That is how the airline knows you hold the card. Add it before you check in.</li>
<li><b>Some cards need you to buy the ticket with the card.</b> United and Alaska ask for this. On an award ticket, that means paying the taxes with the card.</li>
<li><b>The benefit usually only works on flights the airline runs itself.</b> A flight sold by Delta but flown by a partner airline may not count. Check which airline operates the flight before you count on the free bag.</li>
</ul>

<h2>Outside the US</h2>
<p>These are US cards for US airlines. European budget airlines like Ryanair, easyJet and Wizz Air do not offer a card that waives bag fees. There, the cheapest way to fly is still a bag that fits the free under-seat size. See <a href="/guides/underseat-bags-40x30x20/">under-seat bags that fit 40 × 30 × 20 cm</a> and the <a href="/guides/eu-cabin-bag-rules-2027/">2027 EU cabin bag rules</a>.</p>

<p class="src">Sources: card details from <a href="https://thepointsguy.com/credit-cards/credit-cards-with-free-checked-baggage" rel="nofollow noopener">The Points Guy</a>, <a href="https://www.asksebby.com/articles/avoid-checked-bag-fees" rel="nofollow noopener">AskSebby</a>, <a href="https://www.pointsbyj.com/post/the-best-credit-cards-to-avoid-baggage-fees" rel="nofollow noopener">Points by J</a> and <a href="https://www.travelsummary.com/checked-bag-fees/" rel="nofollow noopener">Travel Summary</a>; bag fees from <a href="https://pirg.org/resources/checking-bags-on-a-flight-how-much-does-my-airline-charge/" rel="nofollow noopener">U.S. PIRG</a> and <a href="https://thepointsparty.com/articles/credit-cards-with-free-checked-bags" rel="nofollow noopener">The Points Party</a>. Checked December 2026. We do not earn anything from these cards. If that changes, we will say so on the <a href="/disclosure/">disclosure page</a>.</p>
'''
CARDS_CSS = '<style>.tbl{overflow-x:auto;margin:16px 0}.tbl table{border-collapse:collapse;width:100%;min-width:620px;font-size:16px}.tbl th,.tbl td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}.tbl th{font-size:14px;color:var(--mut);font-weight:700}</style>'
page("guides/free-checked-bag-credit-cards",
     "Credit cards that waive checked bag fees, and when they are worth it (2026)",
     "The cheapest card on Delta, United, American, Southwest, Alaska and JetBlue that waives your first checked bag, who it covers, and a simple sum to see if it pays for itself.",
     "Stop paying $45 a bag",
     "The cheapest card on each US airline that waives your first checked bag, and how to tell if it is worth the fee.",
     "Last checked December 2026", CARDS_BODY, extra_head=CARDS_CSS)
