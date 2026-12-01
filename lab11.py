# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket

async def double(n):
    return n*2

async def gather_doubled(numbers):
    # Outline (write your plan here first): The plan is to have a function that doubles
    # the input given to it. Then well make a list of all the functions we want to run
    # and then we'll call that function in asyncio.gather



    coros = (double(n) for n in numbers)

    return await asyncio.gather(*coros)

async def do_job(label, time):
    await asyncio.sleep(time)

    return label

async def fastest(jobs):
    # Outline: We create a function that waits for the time given, then it returns the label.
    #we'll have all the functions added to a list and then run that list in asyncio.as_completed
    coros = (do_job(name,time) for name,time in jobs)

    for first in asyncio.as_completed(coros):
        return await first


def echo_once(host, port, message):
    # Outline: we start by creating a socket, then connecting to the server, we send the
    #message, then recieve and decode the reply.
    #   ...


    with socket.socket() as client:
        client.connect((host,port))
        client.sendall(message.encode())
        reply = client.recv(1024)


    return reply.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))
    pass


if __name__ == "__main__":
    main()
