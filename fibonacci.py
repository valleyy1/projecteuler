def fibonacci(limit):
        firstnum = 1
        beforenum = 1
        sum = 0
        while firstnum<=limit: 
            #print(firstnum)
            if firstnum % 2 == 0:
                sum += firstnum
            nextnum = firstnum + beforenum
            beforenum = firstnum
            firstnum = nextnum
        print(sum)

def main():
    fibonacci(4000000) 


if __name__ == "__main__":
    main()
