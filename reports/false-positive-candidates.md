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
| `amazonaws.com` | 863 |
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
| `akamaized.net` | 28 |
| `linkedin.com` | 25 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 17 |
| `spotify.com` | 14 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `teams.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d2lp70uu6oz7vk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `uhjgiysb.telemetry.connect.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dvwowtnmyluv4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `lb-matomo-1328854537.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `dciwm24sqj8d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `b.www.walmart.com` | `walmart.com` | subdomain | hagezi_pro |
| `ottl7-l2.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d223xrf0cqrzzz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adlog.vivo.com` | `vivo.com` | subdomain | hagezi_pro |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro, urlhaus |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1zjr9cc2zx7cg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dzv1ekshu2vbs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d3m9ng807i447x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ofkzeokbv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `bloodhound.spotify.com` | `spotify.com` | subdomain | hagezi_pro |
| `rum7.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro |
| `d17m68fovwmgxj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_pro |
| `d2g2u2795e3fzw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2q9y3krdwohfj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `edgetrksvc.ebay.com` | `ebay.com` | subdomain | hagezi_pro |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `pull.mitv.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `metrics.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `sync-yieldmo-com-tf-1869548451.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1yt8zt4633tzi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `t2.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d1fc8wv8zag5ca.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `mads.amazon.com` | `amazon.com` | subdomain | hagezi_pro |
| `tracing.roblox.com` | `roblox.com` | subdomain | hagezi_pro |
| `analytics.mpay.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7897
- exact popular domain: 2
- subdomain of popular: 7895
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2546 |
| `amazonaws.com` | 2080 |
| `googleapis.com` | 570 |
| `xiaomi.com` | 240 |
| `azure.com` | 235 |
| `azurewebsites.net` | 195 |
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
| `app-lifecycle-intelligence-logs-978814483201.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `outlokmailng.netlify.com` | `netlify.com` | subdomain | oisd_big |
| `click.uber.com` | `uber.com` | subdomain | peter_lowe, steven_black |
| `d330aiyvva2oww.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `d17m68fovwmgxj.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `a-collector.errors.ea.com` | `ea.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `chooose-tagmanager-taggingserver-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `prod-analytics-events-lb-1831464947.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `settlingbucketconfiurationserviceprovider.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `matomo-front-1689132076.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d35fgcharv2shj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `qualtrics-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `wflwr-production-tracking.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2bqow4fb67vs2.cloudfront.net` | `cloudfront.net` | subdomain | onehosts_xtra |
| `kgdata-cdn.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `prod-ash-beacon-1960876484.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | steven_black |
| `innertrends.s3.amazonaws.com` | `amazonaws.com` | subdomain | onehosts_xtra |
| `partners-json.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d5ou3dytze6uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `vn-adtech-prod-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `acq-sg.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `androiddiag.discord.com` | `discord.com` | subdomain | hagezi_ultimate |
| `d3f4u3khr0ycep.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `hkilbo-statistics-tracker-webapp-central.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `smetrics.target.com` | `target.com` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china |
| `hu6u9v9t53nwsm55diz1.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big, phishing_army |
| `d275fvz7g8rvo.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `newperspective.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china |
| `elb-jads-nginx-prod-709106446.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `vmss-clarity-ingest-eus.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `smr-worker-tracking-alb-1514603659.ap-northeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `wp.salesforce.com` | `salesforce.com` | subdomain | onehosts_xtra |
| `events-sandbox.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_ultimate |
| `monitoring.shixizhi.huawei.com` | `huawei.com` | subdomain | hagezi_ultimate |
| `6xio05cswqz4dl.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |

## family

- Candidates: 6056
- exact popular domain: 6
- subdomain of popular: 6050
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2759 |
| `amazonaws.com` | 1345 |
| `googleapis.com` | 497 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 136 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `fastly.net` | 66 |
| `mi.com` | 59 |
| `akamaized.net` | 45 |
| `google.com` | 43 |
| `amazon.com` | 42 |
| `apple.com` | 41 |
| `tiktok.com` | 41 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `epicgames.com` | 19 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `teams.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2lp70uu6oz7vk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dciwm24sqj8d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `click.uber.com` | `uber.com` | subdomain | peter_lowe |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2p3h6fha0qln0.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `polandpower.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `dhqbrvplips7x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `starvpn.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_doh_vpn_bypass |
| `d17m68fovwmgxj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `a-collector.errors.ea.com` | `ea.com` | subdomain | hagezi_pro_plus |
| `d2g2u2795e3fzw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `sync-yieldmo-com-tf-1869548451.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `mads.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d17jrd0izycd8u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `settlingbucketconfiurationserviceprovider.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `iot-in-logser.realme.com` | `realme.com` | subdomain | hagezi_pro_plus |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `matomo-front-1689132076.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `6762330791-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d35fgcharv2shj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d21y75miwcfqoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `8732875564-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `qualtrics-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `wflwr-production-tracking.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `prod-sentry-996624870.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `d18p8z0ptb8qab.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1qji4igqoqucw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `d37sevptuztre3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `rtb-us-east.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `vn-adtech-prod-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `nebula-collector.huawei.com` | `huawei.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3319
- exact popular domain: 0
- subdomain of popular: 3319
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1991 |
| `amazonaws.com` | 627 |
| `xiaomi.com` | 96 |
| `mi.com` | 51 |
| `azurewebsites.net` | 49 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `akamaized.net` | 24 |
| `apple.com` | 22 |
| `newrelic.com` | 20 |
| `reddit.com` | 19 |
| `amazon.com` | 17 |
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
| `d2lp70uu6oz7vk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dvwowtnmyluv4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `lb-matomo-1328854537.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `dciwm24sqj8d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `b.www.walmart.com` | `walmart.com` | subdomain | hagezi_normal |
| `ottl7-l2.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d223xrf0cqrzzz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adlog.vivo.com` | `vivo.com` | subdomain | hagezi_normal |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_normal |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zjr9cc2zx7cg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dzv1ekshu2vbs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3m9ng807i447x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ofkzeokbv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `target-us.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d17m68fovwmgxj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_normal |
| `d2g2u2795e3fzw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2q9y3krdwohfj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `edgetrksvc.ebay.com` | `ebay.com` | subdomain | hagezi_normal |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `metrics.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `sync-yieldmo-com-tf-1869548451.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1yt8zt4633tzi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `t2.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d1fc8wv8zag5ca.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `mads.amazon.com` | `amazon.com` | subdomain | hagezi_normal |
| `tracing.roblox.com` | `roblox.com` | subdomain | hagezi_normal |
| `analytics.mpay.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iot-in-logser.realme.com` | `realme.com` | subdomain | hagezi_normal |
| `t1.market.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d2klx87bgzngce.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d15kuuu3jqrln7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-front-1689132076.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |

## pro

- Candidates: 4590
- exact popular domain: 2
- subdomain of popular: 4588
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2117 |
| `amazonaws.com` | 1100 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 126 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 65 |
| `mi.com` | 59 |
| `googleapis.com` | 47 |
| `akamaized.net` | 44 |
| `amazon.com` | 41 |
| `tiktok.com` | 41 |
| `google.com` | 40 |
| `apple.com` | 39 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 24 |
| `fastly.net` | 21 |
| `epicgames.com` | 19 |
| `hubspot.com` | 18 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gtm-dstv-tagging-server.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `teams.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2lp70uu6oz7vk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dvwowtnmyluv4.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `lb-matomo-1328854537.ca-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dciwm24sqj8d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `b.www.walmart.com` | `walmart.com` | subdomain | hagezi_pro_plus |
| `ottl7-l2.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `dl7g9llrghqi1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d223xrf0cqrzzz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adlog.vivo.com` | `vivo.com` | subdomain | hagezi_pro_plus |
| `octoberfp.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus, urlhaus |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d1zjr9cc2zx7cg.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dzv1ekshu2vbs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus, shadowwhisperer_malware |
| `d3m9ng807i447x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ofkzeokbv.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `clgs-prodmus-analytics.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `dhqbrvplips7x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `bloodhound.spotify.com` | `spotify.com` | subdomain | hagezi_pro_plus |
| `rum7.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `rum22.perf.linkedin.com` | `linkedin.com` | subdomain | hagezi_pro_plus |
| `d17m68fovwmgxj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `telemetry.vercel.com` | `vercel.com` | subdomain | hagezi_pro_plus |
| `a-collector.errors.ea.com` | `ea.com` | subdomain | hagezi_pro_plus |
| `d2g2u2795e3fzw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2q9y3krdwohfj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dcqtn1np2a3xz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `edgetrksvc.ebay.com` | `ebay.com` | subdomain | hagezi_pro_plus |
| `d2tkdzior84vck.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `pull.mitv.pandora.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `metrics.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `tag-server-b4fvgygmb7ethygk.westeurope-01.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_pro_plus |
| `sync-yieldmo-com-tf-1869548451.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1yt8zt4633tzi.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1200
- exact popular domain: 0
- subdomain of popular: 1200
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 516 |
| `googleapis.com` | 449 |
| `cloudfront.net` | 188 |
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
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `polandpower.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `settlingbucketconfiurationserviceprovider.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6762330791-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `8732875564-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `tw-account-update.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d5ou3dytze6uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `hu6u9v9t53nwsm55diz1.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6xio05cswqz4dl.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `d21gcldn8gp80l.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `6391872545-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d3kuse4dk8esyh.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, phishing_army, phishing_filter |
| `dsfhsdhd456hd654ghdgdfgh.s3.amazonaws.com` | `amazonaws.com` | subdomain | shadowwhisperer_malware |
| `5242911920-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `q-s3yb3waofgob5283h2.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `ds21f2kftzrpw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `g6fej22mfwcumraf.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `i5tttqdihxnb.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `ml2v6baku1ffhu.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6912325284-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cloudsupport5.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `38jj9nkog6cue.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `6762330791-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1181782394-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `the-mentor.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d1xx2v8vyqtw3p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `mmchart.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `newkste10f57.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `xbasugigqiuegiwqdbsx.s3.ap-northeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, ublock_badware |
| `d107aafi6v8j3q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `bbr-promo.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1182219229-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `gqs7ohgm09537kv.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `6292424743-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6581959769-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `1927784483.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `1231150183-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6762330791-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5242678688-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6235
- exact popular domain: 2
- subdomain of popular: 6233
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2354 |
| `amazonaws.com` | 1749 |
| `googleapis.com` | 554 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 171 |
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
| `d2lp70uu6oz7vk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `app-lifecycle-intelligence-logs-978814483201.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dciwm24sqj8d3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1nubxdgom3wqt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `due5a6x777z0x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1zk0i9yiryb1j.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1z58p17sqvg6o.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `kxq13awi3hqo8l3r.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `polandpower.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dhqbrvplips7x.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d17m68fovwmgxj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `a-collector.errors.ea.com` | `ea.com` | subdomain | hagezi_ultimate |
| `d2g2u2795e3fzw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `chooose-tagmanager-taggingserver-prod.azurewebsites.net` | `azurewebsites.net` | subdomain | hagezi_ultimate |
| `d3srxd2wvksmqd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `sync-yieldmo-com-tf-1869548451.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `mads.amazon.com` | `amazon.com` | subdomain | hagezi_ultimate |
| `d10zqflh5ol9cq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `settlingbucketconfiurationserviceprovider.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `iot-in-logser.realme.com` | `realme.com` | subdomain | hagezi_ultimate |
| `d3j8pfor58pj90.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `vry1c9qmofnkp1uraf7d.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `matomo-front-1689132076.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `6762330791-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `files-permanent-bucket-log-production-eu-central-1.s3.eu-central-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d35fgcharv2shj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d21y75miwcfqoq.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `8732875564-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `qualtrics-events.vimeo.com` | `vimeo.com` | subdomain | hagezi_ultimate |
| `snowplow-collector-v2-1063451203.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `wflwr-production-tracking.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `prod-sentry-996624870.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pgtus6-word-telemetry-vip.officeapps.live.com` | `live.com` | subdomain | hagezi_ultimate |
| `partners-json.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `d18p8z0ptb8qab.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `tw-account-update.s3-website-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d37sevptuztre3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `rtb-us-east.linkedin.com` | `linkedin.com` | subdomain | hagezi_ultimate |
| `d5ou3dytze6uf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `vn-adtech-prod-us-east-1-ad-quality.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |

