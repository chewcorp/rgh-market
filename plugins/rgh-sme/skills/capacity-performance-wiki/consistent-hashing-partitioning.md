---
type: concept
title: Consistent Hashing for Partitioning
description: A hash-ring partitioning scheme where each key maps to a node by walking clockwise from the key's position, so adding or removing a node reshuffles only its immediate neighbors' key ranges instead of the whole cluster.
sources:
  - title: "Dynamo: Amazon's Highly Available Key-value Store"
    resource: "Dynamo: Amazon's Highly Available Key-value Store (DeCandia et al.), §4.2"
---

**Consistent hashing** maps keys to storage nodes on a fixed circular hash space (a **ring**): the largest hash value wraps to the smallest. Each node is assigned one or more positions on the ring; a key is hashed to a position, then assigned to the first node encountered walking **clockwise** from that position whose ring position is greater than the key's. Each node owns the arc of the ring between itself and its predecessor.

## Why It Scales Incrementally

Unlike naive modulo partitioning (`hash(key) % N`), consistent hashing limits the blast radius of membership change: when a node joins or leaves, only the key ranges owned by that node and its immediate ring neighbors move — every other node's assignment stays unchanged. That property is what makes **dynamic partitioning** across a changing node set practical for systems that must grow without a full data reshuffle on every scale event.

## Basic Algorithm Limits

Two problems show up with the simplest form (one random ring position per physical node):

1. **Non-uniform load and data distribution** — random placement does not guarantee equal share of the ring per node, so some nodes end up hotter or holding more keys than others even when access patterns are uniform.
2. **Obliviousness to node capacity heterogeneity** — one ring position per node treats a small machine and a large one as equal partition owners.

Both show up as [hotspotting](hotspotting.md): the aggregate pool may have spare capacity while individual nodes saturate because placement, not total demand, concentrates work.

## Virtual Nodes

The standard fix is **virtual nodes** (also called **tokens** in production systems like Dynamo): instead of one ring position per physical machine, each physical node owns **multiple** positions on the ring. Each virtual node looks like an ordinary node to the lookup algorithm, but one physical host can hold several of them.

Virtual nodes address both basic-algorithm limits:

*   **Load redistribution on failure or maintenance** — when a node disappears, the load it carried spreads across many remaining nodes (each absorbing a slice of its virtual nodes), not just onto one neighbor.
*   **Symmetric rebalancing on join** — a returning or newly added node pulls a roughly equal share from each surviving node rather than stealing one contiguous range from a single predecessor.
*   **Capacity-weighted placement** — a more powerful physical node can be assigned more virtual nodes than a weaker one, so the ring reflects heterogeneous hardware without a separate routing layer.

How many virtual nodes each physical node gets, and whether their positions are chosen randomly or deterministically, is a separate design axis from the ring mechanics themselves — see [consistent-hashing token strategy](consistent-hashing-token-strategy.md) for how one production system traded random vs. deterministic token assignment against bootstrap cost, membership metadata size, and measured load-balancing efficiency. Whether partition count itself is fixed at cluster creation is yet another axis — see [fixed partition count as a scaling ceiling](fixed-partition-count-scaling-ceiling.md).
