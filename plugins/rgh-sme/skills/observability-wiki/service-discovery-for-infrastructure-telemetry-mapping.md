---
type: concept
title: Service Discovery for Infrastructure Telemetry Mapping
description: At scale, manually maintaining which infrastructure metrics belong to which service (via CMDBs or static Nagios configs) breaks down; service-discovery registries let instances self-register so infrastructure telemetry can be organized and queried by service automatically.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 14"
---

When diagnosing a production problem, operators need to answer not just "is the database slow?" but "is the database slow *for this service*?" Historically, linking infrastructure metrics to the service/application they support required manual configuration — ITIL CMDBs, Nagios hostgroup definitions, spreadsheet inventories — which drifted out of date as soon as instances were replaced or rescheduled.

Dynamic environments (hundreds to millions of nodes with ephemeral IPs) make manual mapping untenable. **Service discovery and registration** tools — ZooKeeper, Etcd, Consul, Istio, and similar — let each service instance register its own IP, port, and URI metadata at startup. Infrastructure telemetry collectors can then attach that registration metadata to OS, network, and storage metrics automatically, organizing dashboards and alerts by service rather than by raw hostname.

This is an infrastructure-layer concern within [telemetry definition and scope](telemetry-definition-and-scope.md)'s five-layer model: the *infrastructure* layer's metrics become actionable for application debugging only when they can be correlated to the *application* layer's view of which service is affected. Without automated mapping, infrastructure dashboards show fleet-wide aggregates that obscure which tenant or service is actually suffering — a common source of the [streetlight effect in instrumentation priorities](streetlight-effect-in-instrumentation-priorities.md), where responders stare at familiar fleet graphs while the failing service's slice of the fleet goes unexamined.
