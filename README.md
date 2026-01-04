# Load Balancer Simulation

Event-driven simulation of queueing systems and a simplified load balancer, implemented for **Computer Networks – Homework 4** (Technion).

## Description
- M/M/1/N queue simulation with finite capacity
- Event-driven (arrival & departure events)
- Simplified load balancer routing requests probabilistically to multiple servers
- Poisson arrivals, exponential service times, FIFO discipline
- Requests are dropped when the target queue is full

## Usage
```bash
./simulator T M P1 P2 ... PM λ Q1 Q2 ... QM μ1 μ2 ... μM
```
## Output

- The simulator prints:
- Number of served requests
- Number of dropped requests
- Finish time of the last serviced request
- Average waiting time (served requests only)
- Average service time
