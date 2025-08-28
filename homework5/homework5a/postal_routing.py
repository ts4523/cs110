import sys


def readlines(filename):
    with open(filename) as file:
        return file.readlines()


def writelines(filename, content):
    with open(filename, 'w') as file:
        file.writelines(content)


zip_code_to_delivery_bin = {
        '5208': '16',
        '10118': '4',
        '227': '76',
        '12345': '1',
        '84604': '25',
        '84602': '25',
        '20895': '82'
    }


def map_zip_codes(line):
    for code, delivery_bin in zip_code_to_delivery_bin.items():
        if code == line:
            return delivery_bin

    return 'unknown'


def main(input_txt, output_txt):
    lines = readlines(input_txt)
    zip_codes = ''
    for line in lines:
        line = line.strip()
        split_line = line.split()
        code = split_line[-1]
        zip_code = map_zip_codes(code)
        zip_codes += (zip_code + '\n')
    writelines(output_txt, zip_codes)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
