# Ella server capacity review rule

Trigger a server upgrade review when either of these conditions is met:

1. Activity grows by 50% or more on a sustained basis and resource pressure is visible.
2. Any of the following operational signals appear:
   - RAM is regularly 75 to 80% or higher
   - CPU is regularly 70% or higher
   - disk space is becoming tight
   - response times slow noticeably
   - jobs begin queueing or failing

## Practical meaning
A server upgrade decision should be based on actual system strain, not on activity percentage alone.

## Status language
- researched = we know the rule
- documented = the rule has been written down
- tested = the thresholds are being checked against real system data
- live = an active monitor is running and can alert when the rule is crossed

## Current status
- rule: documented
- automatic monitoring: not yet live
- automatic email alerting: not yet live
