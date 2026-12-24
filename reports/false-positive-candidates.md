# False-positive review candidates

This report lists blocked domains that overlap with a curated list of
popular legitimate services. It is a **prioritisation aid for human
review**, not proof that a block is wrong and never an automatic
allowlist. Some entries may be intentionally blocked, and many real
false positives involve services that are not in the popular-domain
seed list at all.

If a candidate is a genuine false positive, report it with the domain,
the affected output and a short reproduction. Add a reviewed override
to `config/allowlist.txt` or a source-scoped exception in
`config/source-exceptions.yaml`.

## balanced

- Candidates: 3962
- exact popular domain: 2
- subdomain of popular: 3960
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2015 |
| `amazonaws.com` | 865 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 35 |
| `googleapis.com` | 34 |
| `google.com` | 31 |
| `akamaized.net` | 26 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 17 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vaul8.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro, urlhaus |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `fazpowerdenet.tumblr.com` | `tumblr.com` | subdomain | scamblocklist |
| `adserver-1768966121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dc8xl0ndzn2cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `hb-scribd.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1q9g9zqq1ieco.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `apiproxy-logging-s2-709c2e594efdf328.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | hagezi_pro |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dad1mq193mgtr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro |
| `dataplane.rum.il-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads-277240063.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mibi.stat.pt.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d24yj1kykxwq2x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `sentry-1690731577.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d33f51dyacx7bd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3qhzgw2svzcd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `optimize.google.com` | `google.com` | subdomain | hagezi_pro |
| `internal-analytics-na-us-e1-1-prod-894632035.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `djr4k68f8n55o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `server-13-225-78-30.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `usdclog-nginx-hik-connect-india-1580415336.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d29i6o40xcgdai.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `msan5m2h60o3jv9.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dby7kx9z9yzse.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d31s5xi4eq6l6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1dnmhdhg9vg1d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adserver-sync-elb-1682711292.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `dbrpevozgux5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `28fm8cz3umsd.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_filter |
| `snowplow-collector-load-balancer-156346584.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |

## everything

- Candidates: 7896
- exact popular domain: 2
- subdomain of popular: 7894
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2546 |
| `amazonaws.com` | 2082 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 235 |
| `azurewebsites.net` | 194 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 102 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `amazon.com` | 72 |
| `mi.com` | 72 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, turkish_ad_hosts |
| `alb-sentry-https-1498065473.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `hk2sch130021727.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `d29i6o40xcgdai.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `dby7kx9z9yzse.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | abpvn, adrules_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `a1914.dscb.akamai.net` | `akamai.net` | subdomain | onehosts_xtra |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `us-ad-ssp-tracker-nlb-1f9e9f3e32d64555.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `websitereview.corp.apple.com` | `apple.com` | subdomain | onehosts_xtra |
| `5252489227-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `wi283781.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `hb-amergemedia.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `c9-personalized-ads-service-fe.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `tag-server-b4fvgygmb7ethygk.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d1v7zp4iefx112.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dpjlvaveq1byu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `htmlads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, steven_black |
| `d15r06k2ko210l.cloudfront.net` | `cloudfront.net` | subdomain | adrules_china, anti_ad_china, onehosts_xtra |
| `nfe-bucketapk.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |
| `labcorp.customdomains.okta.com` | `okta.com` | subdomain | onehosts_xtra |
| `pandora.mi.com` | `mi.com` | subdomain | hagezi_ultimate, oisd_big |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `azfun-usw1-pxldtacpt-prd.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `6112358632-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `targetingservices.microsoft.com` | `microsoft.com` | subdomain | onehosts_xtra |
| `3tmi0o3zg9bq.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `dvbee3zterhof.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big |
| `ignifyecom.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `dbfu2bd09j3ln.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d33fc9uy0cnxl9.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1n9lkq9g1krc3.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `eventtracking.hubspot.com` | `hubspot.com` | subdomain | hagezi_ultimate |
| `prod-rum-events-1643068923.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `connectio.s3.amazonaws.com` | `amazonaws.com` | subdomain | adguard_dns_filter, frellwit_swedish, hagezi_ultimate, onehosts_xtra |
| `wt-tracking-aws-si-889967107.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `beur-hm-matomo-shared.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3cesrg5igdcgt.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big |

## family

- Candidates: 6140
- exact popular domain: 6
- subdomain of popular: 6134
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2790 |
| `amazonaws.com` | 1365 |
| `googleapis.com` | 499 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 144 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 70 |
| `fastly.net` | 66 |
| `mi.com` | 59 |
| `akamaized.net` | 45 |
| `amazon.com` | 42 |
| `google.com` | 42 |
| `apple.com` | 41 |
| `tiktok.com` | 41 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 24 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `hb-scribd.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `wb-agora-hydra-crash-dumps-phoenix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2f4xhyurl5mf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `apiproxy-logging-s2-709c2e594efdf328.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | hagezi_pro_plus |
| `d2rot7qwz9yij7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dfp-ads.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `alb-sentry-https-1498065473.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `www-googletagmanager.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d29i6o40xcgdai.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dby7kx9z9yzse.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `28fm8cz3umsd.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army, phishing_filter |
| `d1jikhx1ssl81z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1n00bxspg7rxd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `us-ad-ssp-tracker-nlb-1f9e9f3e32d64555.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `annonseweb.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5252489227-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `douc5eip21qn7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `events-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `tag-server-b4fvgygmb7ethygk.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dpjlvaveq1byu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2xmhkjuwxhdnk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `htmlads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `brunoespiao2.s3.amazonaws.com` | `amazonaws.com` | subdomain | stalkerware |
| `d24o98uf90fo7r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1mgcpums0qvsa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2zbpgxs57sg1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `cardapio-api-analytics-prd-alb-19443409.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pandora.mi.com` | `mi.com` | subdomain | hagezi_pro_plus |
| `d3ip4t8fp90x81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `collect.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `ads.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `d2p3vqj5z5rdwv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3318
- exact popular domain: 0
- subdomain of popular: 3318
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1992 |
| `amazonaws.com` | 627 |
| `xiaomi.com` | 96 |
| `mi.com` | 51 |
| `azurewebsites.net` | 50 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `akamaized.net` | 22 |
| `apple.com` | 22 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `azure.com` | 16 |
| `fastly.net` | 16 |
| `google.com` | 16 |
| `googleapis.com` | 9 |
| `spotify.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vaul8.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adserver-1768966121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dc8xl0ndzn2cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `hb-scribd.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1q9g9zqq1ieco.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `apiproxy-logging-s2-709c2e594efdf328.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | hagezi_normal |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dad1mq193mgtr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_normal |
| `dataplane.rum.il-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads-277240063.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d24yj1kykxwq2x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d33f51dyacx7bd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3qhzgw2svzcd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `internal-analytics-na-us-e1-1-prod-894632035.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `djr4k68f8n55o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `usdclog-nginx-hik-connect-india-1580415336.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d29i6o40xcgdai.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dby7kx9z9yzse.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31s5xi4eq6l6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1dnmhdhg9vg1d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adserver-sync-elb-1682711292.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `dbrpevozgux5y.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `snowplow-collector-load-balancer-156346584.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1jikhx1ssl81z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3vt0rqt08ph1x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d31m6w8i2nx65e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dv0uonokej56p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d36s9tmu0jh8rd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ieffz9zqrn09.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4671
- exact popular domain: 2
- subdomain of popular: 4669
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2147 |
| `amazonaws.com` | 1118 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 134 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 67 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `akamaized.net` | 44 |
| `amazon.com` | 41 |
| `tiktok.com` | 41 |
| `apple.com` | 39 |
| `google.com` | 39 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 24 |
| `fastly.net` | 21 |
| `epicgames.com` | 17 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `vaul8.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus, urlhaus |
| `dc9xwpjprguup.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fazpowerdenet.tumblr.com` | `tumblr.com` | subdomain | scamblocklist |
| `adsmarketingfrontend-pa.clients6.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `adserver-1768966121.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dc8xl0ndzn2cb.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `hb-scribd.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1q9g9zqq1ieco.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `wb-agora-hydra-crash-dumps-phoenix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `apiproxy-logging-s2-709c2e594efdf328.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2j74sjmqqyf26.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | hagezi_pro_plus |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dad1mq193mgtr.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `keha-matomo-tmt-qa-qa.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dataplane.rum.il-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `adsense.googleapis.com` | `googleapis.com` | subdomain | hagezi_pro_plus |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads-277240063.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d359wjs9dpy12d.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `mibi.stat.pt.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d24yj1kykxwq2x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sentry-1690731577.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d33f51dyacx7bd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dfp-ads.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d3qhzgw2svzcd4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `alb-sentry-https-1498065473.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `optimize.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `internal-analytics-na-us-e1-1-prod-894632035.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `djr4k68f8n55o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `server-13-225-78-30.fra2.r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `usdclog-nginx-hik-connect-india-1580415336.ap-south-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d8ghbpr3r4dzt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `www-googletagmanager.l.google.com` | `google.com` | subdomain | hagezi_pro_plus |
| `d29i6o40xcgdai.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `msan5m2h60o3jv9.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `dby7kx9z9yzse.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d31s5xi4eq6l6p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1203
- exact popular domain: 0
- subdomain of popular: 1203
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 518 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 189 |
| `azurewebsites.net` | 17 |
| `substack.com` | 8 |
| `zendesk.com` | 6 |
| `slack.com` | 5 |
| `azure.com` | 4 |
| `tumblr.com` | 2 |
| `auth0.com` | 1 |
| `fastly.net` | 1 |
| `gstatic.com` | 1 |
| `monday.com` | 1 |
| `sentry.io` | 1 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `28fm8cz3umsd.s3.eu-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `5252489227-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `wi283781.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1v7zp4iefx112.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `brunoespiao2.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `nfe-bucketapk.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `6112358632-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `3tmi0o3zg9bq.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `6861693947-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bbr-promo.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d27qdop2sa027t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d1lxhc4jvstzrp.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `4660389650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1182270532-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bee-apps.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1181606740-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `amzn-lmerobrzvsd.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6192061962-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5252793770-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242678688-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8992237636-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `9s8gngj5fbxzou.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d2fmogbhn5i8qg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d3hg0xriyu9bjh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `d3ff8olul1r3ot.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d128xibclnq36p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `1231517347-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `rab-cfkd0-dkjsj.s3.eu-north-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5992943901-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dv25cfe4fmu5k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `h0j99c1ka032mamd84hd.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d3so1q8pr29y0t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, ublock_badware |
| `d3ixcffzcz1zze.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `4960230184-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8991213898-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dig8srs7dv7t5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `r3zoen8vxvsr5mygyezm.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `obx9oo5ehhsv3jj.s3-website-us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `5251478807-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `uhu506bb.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6235
- exact popular domain: 2
- subdomain of popular: 6233
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2353 |
| `amazonaws.com` | 1751 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 172 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 68 |
| `azure.com` | 68 |
| `mi.com` | 61 |
| `akamaized.net` | 59 |
| `amazon.com` | 49 |
| `google.com` | 49 |
| `linkedin.com` | 47 |
| `tiktok.com` | 44 |
| `samsung.com` | 37 |
| `fastly.net` | 26 |
| `hubspot.com` | 26 |
| `reddit.com` | 26 |
| `epicgames.com` | 24 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `hb-scribd.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2dzy45qo641nc.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `wb-agora-hydra-crash-dumps-phoenix.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `apiproxy-logging-s2-709c2e594efdf328.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `fcmatch.youtube.com` | `youtube.com` | subdomain | hagezi_ultimate |
| `d2qqc8ssywi4j6.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dfp-ads.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `alb-sentry-https-1498065473.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `www-googletagmanager.l.google.com` | `google.com` | subdomain | hagezi_ultimate |
| `d29i6o40xcgdai.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dby7kx9z9yzse.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3c8qkugf20idt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `proxy-skadnetwork.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `d1jikhx1ssl81z.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2jycu2xjxmle1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `us-ad-ssp-tracker-nlb-1f9e9f3e32d64555.elb.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `annonseweb.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5252489227-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `wi283781.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `hb-amergemedia.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `c9-personalized-ads-service-fe.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `events-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `tag-server-b4fvgygmb7ethygk.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d1v7zp4iefx112.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `dpjlvaveq1byu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `htmlads.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `hunt-saas-logs-ap.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `brunoespiao2.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, stalkerware |
| `d24o98uf90fo7r.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nfe-bucketapk.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1qk9ujrmkucbl.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1mgcpums0qvsa.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2zbpgxs57sg1k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3pel2vlstnlu9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `cardapio-api-analytics-prd-alb-19443409.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pandora.mi.com` | `mi.com` | subdomain | hagezi_ultimate |
| `d3ip4t8fp90x81.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d3ojfshdw1hp8b.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `collect.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |
| `ads.reddit.com` | `reddit.com` | subdomain | hagezi_ultimate |

