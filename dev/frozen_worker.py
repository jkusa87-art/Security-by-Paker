"""Console-only worker bootloader entry: three fixed modes, no arbitrary execution."""
import sys

def main():
    if len(sys.argv)<2:
        return 2
    mode=sys.argv.pop(1)
    if mode=="feed":
        from shared.feed_transport import worker_main
        worker_main()
        return 0
    if mode=="yara" and len(sys.argv)==2 and sys.argv[1] in ("compile","scan"):
        from shared.yara_worker import main as yara_main
        yara_main()
        return 0
    if mode=="clam" and (len(sys.argv)==4 or len(sys.argv)==5 and sys.argv[1]=="daemon"):
        from shared.clam_worker import main as clam_main
        return clam_main(sys.argv[1:])
    return 2

if __name__=="__main__":
    sys.exit(main())
