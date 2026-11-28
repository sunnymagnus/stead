def append_tag(tag : str , bucket : list=None ) -> list :

    if bucket is None :
        bucket=[]
    bucket.append(tag)
    return bucket

def main():
    print(append_tag("T1"))
    print(append_tag("T2"))
    print(append_tag("T3"))

if __name__  == "__main__" :
    main()
