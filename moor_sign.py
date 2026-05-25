import sys
import struct
import os

def create_pos_sign(input_file, output_file):
    with open(input_file, 'rb') as f:
        data = f.read()

    dnx_pos = data.find(b'$DnX')
    osr_pos = data.find(b'$OSR')
    posi_pos = data.find(b'POSI')
    android_pos = data.find(b'ANDROID!')
    dnx_osr = data.find(b'DNX_OSR')

    print(f"Input file size: {len(data)} bytes")
    print(f"Position 'ANDROID!': {android_pos}")
    print(f"Position '$DnX': {dnx_pos}")
    print(f"Position '$OSR': {osr_pos}")
    print(f"Position 'POSI': {posi_pos}")
    print(f"Position 'DNX_OSR': {dnx_osr}")

    if dnx_pos != -1:
        print("[+] Found $DnX! Cutting from this position...")
        output_data = data[dnx_pos:]
        posi_header = b'POSI' + struct.pack('<I', len(output_data)) + b'\x00' * 248
        final_data = posi_header + output_data

    elif dnx_osr != -1:
        print("[+] Found DNX_OSR! Cutting from this position...")
        output_data = data[dnx_osr:]
        posi_header = b'POSI' + struct.pack('<I', len(output_data)) + b'\x00' * 248
        final_data = posi_header + output_data

    elif android_pos != -1 and android_pos > 256:
        print("[+] Cutting first " + str(android_pos) + " bytes before ANDROID!...")
        output_data = data[:android_pos]
        posi_header = b'POSI' + struct.pack('<I', len(output_data)) + b'\x00' * 248
        final_data = posi_header + output_data

    else:
        print("[!] Nothing found. Taking first 4MB as FW part...")
        output_data = data[:4194304]
        posi_header = b'POSI' + struct.pack('<I', len(output_data)) + b'\x00' * 248
        final_data = posi_header + output_data

    with open(output_file, 'wb') as f:
        f.write(final_data)

    print(f"[+] Created file: {output_file} ({len(final_data)} bytes)")
    print("[+] DONE! You can use this file in xFSTK as --osimage")
    return True

def create_dnx_fwr(input_file, output_file):
    with open(input_file, 'rb') as f:
        data = f.read()

    ifwi_pos = data.find(b'IFWI!!!!')
    umip_pos = data.find(b'UMIP')

    print(f"\nCreating dnx_fwr.bin...")
    print(f"Position IFWI!!!!: {ifwi_pos}")
    print(f"Position UMIP: {umip_pos}")

    if ifwi_pos != -1:
        output_data = data[ifwi_pos:]
        print(f"[+] Found IFWI!!!! Cutting from position {ifwi_pos}")
    elif umip_pos != -1:
        output_data = data[umip_pos:]
        print(f"[+] Found UMIP. Cutting from position {umip_pos}")
    else:
        output_data = data
        print("[!] Nothing found, copying entire file")

    with open(output_file, 'wb') as f:
        f.write(output_data)

    print(f"[+] Created file: {output_file} ({len(output_data)} bytes)")
    return True

if __name__ == '__main__':
    print("=" * 60)
    print("  MooreField Sign - Utility for creating POS_sign files")
    print("  For Intel Moorefield devices")
    print("  Recovered by MrN3lson")
    print("  NOTE: This is a recovered script and may behave")
    print("  slightly differently than the original")
    print("=" * 60)
    print()

    if len(sys.argv) < 3:
        print("Usage:")
        print("  python3 moor_sign.py <input_file> <output_file>")
        print()
        print("Examples:")
        print("  python3 moor_sign.py droidboot_sign.bin droidboot_dnx.img.POS_sign.bin")
        print("  python3 moor_sign.py bootloader.img dnx_fwr.bin")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    if not os.path.exists(input_file):
        print(f"[!!!] ERROR: File {input_file} not found!")
        sys.exit(1)

    if 'pos_sign' in output_file.lower() or 'POS' in output_file:
        create_pos_sign(input_file, output_file)
    elif 'fwr' in output_file.lower() or 'dnx' in output_file.lower():
        create_dnx_fwr(input_file, output_file)
    else:
        print("[!] Cannot determine output file type.")
        print("    Use 'POS_sign' or 'fwr' in the filename.")
        sys.exit(1)

    print()
    print("=" * 60)
    print("  COMPLETE! File ready for use in xFSTK.")
    print("=" * 60)
