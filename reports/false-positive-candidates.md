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

- Candidates: 3852
- exact popular domain: 2
- subdomain of popular: 3850
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2006 |
| `amazonaws.com` | 775 |
| `xiaomi.com` | 176 |
| `microsoft.com` | 98 |
| `live.com` | 88 |
| `azurewebsites.net` | 61 |
| `mi.com` | 58 |
| `apple.com` | 37 |
| `samsung.com` | 37 |
| `tiktok.com` | 36 |
| `amazon.com` | 34 |
| `googleapis.com` | 34 |
| `google.com` | 30 |
| `linkedin.com` | 26 |
| `akamaized.net` | 24 |
| `reddit.com` | 21 |
| `azure.com` | 17 |
| `fastly.net` | 15 |
| `spotify.com` | 13 |
| `hubspot.com` | 12 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `eu-office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `d2ga0x5nt7ml6e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dmg0877nfcvqj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `781081410579-uspro-s3-telemetry-overflow.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `jioads.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro |
| `data.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d2q7jbv4xtaizs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ads.facebook.com` | `facebook.com` | subdomain | hagezi_pro |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `prd-dvc-pod1-telemetry-alb-podlb-1839613386.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `bldr.mkt.samsung.com` | `samsung.com` | subdomain | hagezi_pro |
| `d3jcjsor8fnmka.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1ev4o49j4zqc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `drf8e429z5jzt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `adeventtracker.spotify.com` | `spotify.com` | subdomain | hagezi_pro |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `bingads.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d2ewlfde9nvzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1tttug1538qv1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `event-log-producer-alb-1487800978.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d2kdqj6gjm17ok.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d1b82hscw3e9o2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d23h3o5tkgytgm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `iad.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `plausible-stormstrik-alb-855668599.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `ffc-word-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `app-events.infoapps.apple.com` | `apple.com` | subdomain | hagezi_pro |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `dhpikd1t89arn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `stats.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro |
| `d15yg5thi9b6xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |
| `d38itq6vdv6gr9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro |

## everything

- Candidates: 7838
- exact popular domain: 2
- subdomain of popular: 7836
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2544 |
| `amazonaws.com` | 2027 |
| `googleapis.com` | 571 |
| `xiaomi.com` | 240 |
| `azure.com` | 235 |
| `azurewebsites.net` | 196 |
| `microsoft.com` | 178 |
| `windows.com` | 120 |
| `apple.com` | 102 |
| `live.com` | 99 |
| `akamaized.net` | 89 |
| `google.com` | 76 |
| `mi.com` | 72 |
| `amazon.com` | 71 |
| `samsung.com` | 63 |
| `netlify.com` | 58 |
| `linkedin.com` | 56 |
| `facebook.com` | 49 |
| `tiktok.com` | 49 |
| `americanexpress.com` | 46 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `781081410579-uspro-s3-telemetry-overflow.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `5732762143-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2t953dxm5i0o5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `f1.market.xiaomi.com` | `xiaomi.com` | subdomain | onehosts_xtra |
| `gct.americanexpress.com` | `americanexpress.com` | subdomain | adrules_china, anti_ad_china, hagezi_ultimate, onehosts_xtra |
| `6912395706-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `it-adt-playeranalytics-prod-lb-48df7ec15be9ee39.elb.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `dpsq2uzakdgqz.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dea9webxhb7gu.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `bucket-pbyvflugbkgg.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1u5ibtsigyagv.cloudfront.net` | `cloudfront.net` | subdomain | abpvn, adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `dl7ap6s51t74grb.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | oisd_big, urlhaus |
| `logging.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `adktracking02-1349985346.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `ax-devops-0-sentry-targetgroup-1104337921.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dgcbxsxpz6nta.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `inneractive-assets.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, oisd_big, onehosts_xtra |
| `ddzuuyx7zj81k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d1tjxs5ylo6ah7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `servicedataoffice.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `99mexgnpoo2ozapj0x4l.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2dyjetg3tc2wn.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d1p7gp5w97u7t7.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `beacon.twitch.tv` | `twitch.tv` | subdomain | hagezi_ultimate |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `pagead.google.com` | `google.com` | subdomain | abpvn, adrules_china, anti_ad_china |
| `idiagnostics.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `hk2sch130022035.wns.windows.com` | `windows.com` | subdomain | adrules_china, anti_ad_china |
| `p6t-prod-tracking-page-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pushd-frame-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1e3vw6pz2ty1m.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `d2o67tzzxkqap2.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra |
| `526088041474-prod-fingerprint-assets.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate, onehosts_xtra |
| `d169bbxks24g2u.cloudfront.net` | `cloudfront.net` | subdomain | adguard_dns_filter, adrules_china, anti_ad_china, hagezi_ultimate, oisd_big, onehosts_xtra, steven_black |
| `nhdata.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, oisd_big |

## family

- Candidates: 6042
- exact popular domain: 6
- subdomain of popular: 6036
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2785 |
| `amazonaws.com` | 1270 |
| `googleapis.com` | 500 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 143 |
| `microsoft.com` | 121 |
| `live.com` | 89 |
| `azure.com` | 71 |
| `fastly.net` | 65 |
| `mi.com` | 59 |
| `akamaized.net` | 44 |
| `amazon.com` | 41 |
| `apple.com` | 41 |
| `google.com` | 41 |
| `tiktok.com` | 41 |
| `samsung.com` | 38 |
| `linkedin.com` | 34 |
| `reddit.com` | 26 |
| `hubspot.com` | 23 |
| `epicgames.com` | 19 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3ba4bjdu13bqk.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `781081410579-uspro-s3-telemetry-overflow.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `5732762143-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `event-log-producer-alb-1487800978.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2kdqj6gjm17ok.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d23h3o5tkgytgm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `5532353374-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d3bgypqca3lh3w.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_doh_vpn_bypass |
| `gct.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_pro_plus |
| `d2ob6t3bgjo11t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `6912395706-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `d21m0ezw6fosyw.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dpsq2uzakdgqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dea9webxhb7gu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `url-shortenr-2d4.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_urlshortener |
| `dns2.nextdns.io` | `nextdns.io` | subdomain | hagezi_doh_vpn_bypass |
| `bucket-pbyvflugbkgg.s3.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `q1uy68f7gvbxeeyvlotk.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | phishing_army |
| `d1u5ibtsigyagv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `dl7ap6s51t74grb.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `motel-rum-production-145699633.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `weather-analytics-events.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d10wfab8zt419p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d.reddit.com` | `reddit.com` | subdomain | hagezi_pro_plus |
| `adktracking02-1349985346.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ax-devops-0-sentry-targetgroup-1104337921.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dgcbxsxpz6nta.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `juniper-domains-nlb-d1eb38478f6cca47.elb.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `collector-proxy-alb-1422516912.ap-southeast-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `ads.pinterest.com` | `pinterest.com` | subdomain | hagezi_pro_plus, peter_lowe |
| `inneractive-assets.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1tjxs5ylo6ah7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2va1d0hpla18n.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `importantdocumentscopys.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |

## lite

- Candidates: 3222
- exact popular domain: 0
- subdomain of popular: 3222
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 1989 |
| `amazonaws.com` | 587 |
| `xiaomi.com` | 70 |
| `azurewebsites.net` | 47 |
| `mi.com` | 47 |
| `samsung.com` | 40 |
| `microsoft.com` | 35 |
| `tiktok.com` | 35 |
| `apple.com` | 20 |
| `newrelic.com` | 20 |
| `akamaized.net` | 19 |
| `reddit.com` | 19 |
| `amazon.com` | 16 |
| `google.com` | 15 |
| `azure.com` | 14 |
| `fastly.net` | 14 |
| `googleapis.com` | 9 |
| `ebay.com` | 8 |
| `hubspot.com` | 8 |
| `linkedin.com` | 8 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ga0x5nt7ml6e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dmg0877nfcvqj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `781081410579-uspro-s3-telemetry-overflow.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `jioads.akamaized.net` | `akamaized.net` | subdomain | hagezi_normal |
| `data.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d2q7jbv4xtaizs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `ads.facebook.com` | `facebook.com` | subdomain | hagezi_normal |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `prd-dvc-pod1-telemetry-alb-podlb-1839613386.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `bldr.mkt.samsung.com` | `samsung.com` | subdomain | hagezi_normal |
| `d3jcjsor8fnmka.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1ev4o49j4zqc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `drf8e429z5jzt.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `adeventtracker.spotify.com` | `spotify.com` | subdomain | hagezi_normal |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `bingads.microsoft.com` | `microsoft.com` | subdomain | hagezi_normal |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_normal |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2ewlfde9nvzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1tttug1538qv1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2kdqj6gjm17ok.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1b82hscw3e9o2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d23h3o5tkgytgm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `iad.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `plausible-stormstrik-alb-855668599.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_normal |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `app-events.infoapps.apple.com` | `apple.com` | subdomain | hagezi_normal |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dhpikd1t89arn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `stats.music.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_normal |
| `d15yg5thi9b6xv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d38itq6vdv6gr9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d2sn24mi2gn24v.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `d1yyhdmsmo3k5p.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |
| `dqhi3ea93ztgv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_normal |

## pro

- Candidates: 4573
- exact popular domain: 2
- subdomain of popular: 4571
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2143 |
| `amazonaws.com` | 1023 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 133 |
| `microsoft.com` | 120 |
| `live.com` | 89 |
| `azure.com` | 68 |
| `mi.com` | 59 |
| `googleapis.com` | 49 |
| `akamaized.net` | 43 |
| `tiktok.com` | 41 |
| `amazon.com` | 40 |
| `apple.com` | 39 |
| `google.com` | 38 |
| `samsung.com` | 37 |
| `linkedin.com` | 34 |
| `reddit.com` | 25 |
| `hubspot.com` | 23 |
| `fastly.net` | 20 |
| `epicgames.com` | 19 |

Sample candidates:

| Blocked | Popular | Relation | Sources |
| --- | --- | --- | --- |
| `gateway-ink.amazon.com` | `amazon.com` | subdomain | hagezi_pro_plus |
| `d3u8vuldqjolr7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `eu-office.events.data.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `d2ga0x5nt7ml6e.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `781081410579-uspro-s3-telemetry-overflow.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `dmg0877nfcvqj.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `jioads.akamaized.net` | `akamaized.net` | subdomain | hagezi_pro_plus |
| `data.game.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_pro_plus |
| `d2q7jbv4xtaizs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ads.facebook.com` | `facebook.com` | subdomain | hagezi_pro_plus |
| `d13nu0oomnx5ti.cloudfront.net` | `cloudfront.net` | subdomain | dandelion_antimalware, hagezi_pro_plus |
| `d1zvjxpgjx3irs.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `prd-dvc-pod1-telemetry-alb-podlb-1839613386.us-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `bldr.mkt.samsung.com` | `samsung.com` | subdomain | hagezi_pro_plus |
| `d3jcjsor8fnmka.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `vmss-clarity-ingest-eus.eastus.cloudapp.azure.com` | `azure.com` | subdomain | hagezi_pro_plus |
| `d1ev4o49j4zqc3.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `adeventtracker.spotify.com` | `spotify.com` | subdomain | hagezi_pro_plus |
| `d1bl8bfaqefxg9.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1udjti6mtxz9q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `bingads.microsoft.com` | `microsoft.com` | subdomain | hagezi_pro_plus |
| `arclight.vimeo.com` | `vimeo.com` | subdomain | hagezi_pro_plus |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d2ewlfde9nvzf.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `matomo-wpmudev-analytics1-925643958.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1tttug1538qv1.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `event-log-producer-alb-1487800978.eu-west-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d2kdqj6gjm17ok.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d1b82hscw3e9o2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d23h3o5tkgytgm.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `d20903hof2l33q.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `iad.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `plausible-stormstrik-alb-855668599.us-east-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_pro_plus |
| `d1lky2ntb9ztpd.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `ffc-word-telemetry.officeapps.live.com` | `live.com` | subdomain | hagezi_pro_plus |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `track-ap1.hubspot.com` | `hubspot.com` | subdomain | hagezi_pro_plus |
| `app-events.infoapps.apple.com` | `apple.com` | subdomain | hagezi_pro_plus |
| `d39w0kom5uu14t.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_pro_plus |
| `measurement.us.lg.com` | `lg.com` | subdomain | hagezi_pro_plus |

## security

- Candidates: 1140
- exact popular domain: 0
- subdomain of popular: 1140
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `amazonaws.com` | 457 |
| `googleapis.com` | 450 |
| `cloudfront.net` | 185 |
| `azurewebsites.net` | 18 |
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
| `5732762143-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5532353374-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6912395706-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `bucket-pbyvflugbkgg.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `q1uy68f7gvbxeeyvlotk.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `dl7ap6s51t74grb.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `jnswire.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `servicedataoffice.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `99mexgnpoo2ozapj0x4l.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `sdo6caaca3d-us-east-2.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6812103650-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d39xdw70idetkz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `8821979963-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `nhdata.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `8883141920-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6423109500-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6772270547-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5512467637-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dzhzp0zlnyoe8.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `d246saqh390j7c.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `5130123608-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `matchmaker7.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `8961417159-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dzupi9b81okew.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif, shadowwhisperer_malware |
| `amzn-eivrbidcfv.s3.ap-southeast-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `p8owdb0cubr6.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `5273094474-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `d33nluofm5criy.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_tif |
| `7352232859-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6423109500-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `hu6u9v9t53nwsm55diz1.s3.eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6772441322-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `cloudspechierde.storage.googleapis.com` | `googleapis.com` | subdomain | phishing_army |
| `smoefs05685v.s3.ap-southeast-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `6772222301-firmy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7422045141-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `6762330791-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `5372585531-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `7681774863-doradztwo.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |

## ultimate

- Candidates: 6175
- exact popular domain: 2
- subdomain of popular: 6173
- blocked ancestor of popular: 0
- wildcard covers popular: 0

Most affected popular domains:

| Popular domain | Candidates |
| --- | ---: |
| `cloudfront.net` | 2351 |
| `amazonaws.com` | 1698 |
| `googleapis.com` | 555 |
| `xiaomi.com` | 175 |
| `azurewebsites.net` | 172 |
| `microsoft.com` | 97 |
| `live.com` | 93 |
| `apple.com` | 68 |
| `azure.com` | 68 |
| `mi.com` | 61 |
| `akamaized.net` | 59 |
| `google.com` | 49 |
| `amazon.com` | 48 |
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
| `781081410579-uspro-s3-telemetry-overflow.s3.us-east-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `5732762143-rejestr.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `dfwbfr2blhmr5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2t953dxm5i0o5.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `db033pq6bj64g.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `gct.americanexpress.com` | `americanexpress.com` | subdomain | hagezi_ultimate |
| `6912395706-prawnicy.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `it-adt-playeranalytics-prod-lb-48df7ec15be9ee39.elb.eu-south-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `offerit-track-lb-653047011.us-east-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dpsq2uzakdgqz.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dea9webxhb7gu.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `bucket-pbyvflugbkgg.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif, phishing_army |
| `d1u5ibtsigyagv.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `dl7ap6s51t74grb.s3.ap-south-1.amazonaws.com` | `amazonaws.com` | subdomain | urlhaus |
| `logging.googleapis.com` | `googleapis.com` | subdomain | hagezi_ultimate |
| `gci-matomo-1676109296.eu-west-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `adktracking02-1349985346.eu-west-3.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d2d6cf2do9znht.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `ax-devops-0-sentry-targetgroup-1104337921.ap-southeast-2.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `dgcbxsxpz6nta.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `inneractive-assets.s3-eu-west-1.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `ddzuuyx7zj81k.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1tjxs5ylo6ah7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `servicedataoffice.s3.us-east-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `99mexgnpoo2ozapj0x4l.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `d2dyjetg3tc2wn.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d1p7gp5w97u7t7.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `beacon.twitch.tv` | `twitch.tv` | subdomain | hagezi_ultimate |
| `6772270547-telefony.storage.googleapis.com` | `googleapis.com` | subdomain | hagezi_tif, phishing_army |
| `idiagnostics.apple.com` | `apple.com` | subdomain | hagezi_ultimate |
| `p6t-prod-tracking-page-assets.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `pushd-frame-logs.s3.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d1e3vw6pz2ty1m.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `d2o67tzzxkqap2.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `526088041474-prod-fingerprint-assets.s3.us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `d169bbxks24g2u.cloudfront.net` | `cloudfront.net` | subdomain | hagezi_ultimate |
| `nhdata.s3-us-west-2.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_tif |
| `sentry-infra-alb-2080716623.eu-central-1.elb.amazonaws.com` | `amazonaws.com` | subdomain | hagezi_ultimate |
| `userid.xiaomi.com` | `xiaomi.com` | subdomain | hagezi_ultimate |
| `observe.gitlab.com` | `gitlab.com` | subdomain | hagezi_ultimate |

