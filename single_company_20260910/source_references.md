# Code and pipeline evidence locations

These references point to the reviewed local sources. Deployed behavior is evidenced separately by `calls/` and `deployed_tools.json`; local code is not assumed to be the exact deployed build.

| Review finding | Source location |
|---|---|
| Capped met/missed retrieval and derived denominator | [MCP credibility aggregation](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:894) |
| Upstream consistency direction and selected met/missed examples | [WTT collective prompt](C:/Users/manur/Repos/wm-aiConcall/wtt/prompts.py:177) |
| Current E/P/N action-tag definitions | [Concall output schema](C:/Users/manur/Repos/wm-aiConcall/OUTPUT_SCHEMA.md:180) |
| P/N interpreted as bullish/cautious; no flags becomes aligned | [Divergence implementation](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:2697) |
| Wrong consistency threshold in generated investment brief | [Company-brief playbook](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/skills/company-brief.md:31) |
| PPT key and metadata producer | [PPT vector writer](C:/Users/manur/Repos/wm-s3Vector/ppt/vector_utils.py:164) |
| PPT filter recommendations and filter construction | [Presentation MCP tool](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:1320) |
| Concall raw-key construction and PPT ordinary-S3 listing | [Raw-document MCP tool](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:1437) |
| Newer local source read path, absent in deployed tool list | [Source-data tool](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:1592) |
| SQL news mode requires filter; other values fall through | [News mode routing](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:1181) |
| Vector top-k query implementation | [S3 Vector client](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/s3v_client.py:221) |
| WTT/news ticker-only filters inside a quarter loop | [Timeline retrieval](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/server.py:3251) |
| Missing fundamentals/shareholding relation and fixed estimate years | [Quant SQL client](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/pg_quant_client.py:335) |
| Missing liquidity column | [Market SQL client](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/pg_market_client.py:300) |
| AUM growth interpreted as flows/accumulation | [Smart-money playbook](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/skills/smart-money.md:47) |
| Factor buckets documented as 0–4 | [Quant-profile playbook](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/skills/quant-profile.md:13) |
| Broadcast date, calendar window and quarter-end fallback | [Earnings-reaction playbook](C:/Users/manur/Repos/wm-finlensAI/backend/app/mcp_server/skills/earnings-reaction.md:12) |
| Ingestion scheduling/coverage gaps documented 9 September | [S3 Vector known gaps](C:/Users/manur/Repos/wm-s3Vector/README.md:1533) |
| Previous evaluation used a different tool interface/method | [March evaluation report](C:/Users/manur/Repos/wm-finlensAI/scripts/eval/results/tool_analysis_report.md:1) |

For exact current source hashes, see [source_integrity.json](source_integrity.json). Application source was read but not changed during this evaluation.
