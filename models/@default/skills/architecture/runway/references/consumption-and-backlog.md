# Runway consumption and the backlog

How runway is used up and replenished release by release, and how enablers reach the backlog and the estimate.

## Consumption and replenishment

Each release section shows three things:

- **Uses:** the enablers built in earlier releases that this release's features build on.
- **Builds:** the enablers this release must deliver for its own features and for the next release.
- **Runway left:** the enablers in place at the end of the release that no planned feature has used yet, and the release that will use them.

A release that builds no enabler for the next one runs the runway down; say so when it happens and what it puts at risk. A large stock of enablers no feature uses for several releases is runway built ahead of need; say so and ask whether it should wait.

## Into the backlog and the estimate

Enablers are work, and they compete with features for capacity. The requirements analyst takes each enabler into the backlog and the estimate, in the catalogue's terms. The runway plan gives the analyst what that needs: the enabler, its type, what it unblocks, the release it is needed by and its source. It proposes no size and no priority; the analyst and the person who owns the release plan set those.

## Revisiting the plan

Revisit the runway plan when the catalogue's priorities or horizons change, when an ADR is decided, or when an exploration enabler reports. A changed plan is a new version of the file that names the one it replaces.
