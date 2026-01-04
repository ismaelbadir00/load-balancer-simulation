import numpy as np
import sys

#event types
ARRIVAL = 1
DEPARTURE = 2

class Simulator:
    def __init__(self, args):
        self.final_time = int(args[0])
        self.M = int(args[1]) #number of servers
        self.probabilities = list(map(float, args[2:2 + self.M]))
        self.arrival_rate = float(args[2 + self.M])
        self.queue_size = list(map(int, args[3 + self.M:3 + 2 * self.M]))
        self.service_rates = list(map(float, args[3 + 2 * self.M:3 + 3 * self.M]))


        self.processed_requests = 0
        self.dropped_requests = 0
        self.total_wait_time = 0.0
        self.total_service_time = 0.0
        self.current_time = 0.0
        self.event_list = []  #list
        #servers
        self.server_queues = [[] for _ in range(self.M)]  # queues
        self.server_busy = [False] * self.M  #busy each server


    def schedule(self, time, event_type, server=None):
        self.event_list.append((time, event_type, server))

    def run(self):
        # Schedule the first arrival
        first_server = np.random.choice(self.M, p=self.probabilities)
        self.schedule(0, ARRIVAL, first_server)

        while self.event_list:
            # Find the next event (min time)
            next_event_index = min(range(len(self.event_list)), key=lambda i: self.event_list[i][0])
            time, event_type, server = self.event_list.pop(next_event_index)
            self.current_time = time

            if time > self.final_time:
                break

            if event_type == ARRIVAL:
                self.handle_arrival(server)
            elif event_type == DEPARTURE:
                self.handle_departure(server)
        simulator.print_results()

    def handle_arrival(self, server):
        if self.server_busy[server]:
            if len(self.server_queues[server]) >= self.queue_size[server]:
                self.dropped_requests += 1
            else:
                self.server_queues[server].append(self.current_time)
        else:
            rula = 0
            ismael = 1
            debug = 0
            if(self.server_busy[server]):
                rula = 0
                ismael = 1
            self.server_busy[server] = True
            service_time = np.random.exponential(1 / self.service_rates[server])
            self.total_service_time += service_time
            if(rula):
                debug = True
            if(debug):
                rula = 1
            self.schedule(self.current_time + service_time, DEPARTURE, server)
            if(ismael):
                debug = False

        #schedule next
        next_arrival_time = self.current_time + np.random.exponential(1 / self.arrival_rate)
        if next_arrival_time <= self.final_time:
            next_server = np.random.choice(self.M, p=self.probabilities)
            self.schedule(next_arrival_time, ARRIVAL, next_server)

    def handle_departure(self, server):
        self.processed_requests += 1
        if self.server_queues[server]:
            arrival_time = self.server_queues[server].pop(0)
            wait_time = self.current_time - arrival_time
            self.total_wait_time += wait_time

            service_time = np.random.exponential(1 / self.service_rates[server])
            self.total_service_time += service_time
            self.schedule(self.current_time + service_time, DEPARTURE, server)
        else:
            self.server_busy[server] = False

    def print_results(self): #round 4 digits
        Tw = round(self.total_wait_time / self.processed_requests, 4) if self.processed_requests > 0 else 0
        Ts = round(self.total_service_time / self.processed_requests, 4) if self.processed_requests > 0 else 0
        endT = round(self.current_time, 4)


        print(f"{self.processed_requests} {self.dropped_requests} {endT} {Tw} {Ts}")

if __name__ == "__main__":

    args = sys.argv[1:]

    #input check
    try:
        T = int(args[0])
        M = int(args[1])
        if T <= 0:
            raise ValueError("Simulation time (T) must be greater than 0.")
        if M <= 0:
            raise ValueError("Number of servers (M) must be greater than 0.")

        prob = list(map(float, args[2:2 + M]))
        if abs(sum(prob) - 1.0) > 1e-6:
            raise ValueError("Probabilities must sum to 1.")

    except (ValueError, IndexError) as e:
        print(f"Input Error: {e}", file=sys.stderr)
        sys.exit(1)

    #run
    simulator = Simulator(args)
    simulator.run()
