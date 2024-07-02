
output = open('upload.txt', 'w', encoding='gbk')

if __name__ == '__main__':
    with open('edu_upload.txt', 'r', encoding='utf-8') as f:
        line_num = 0
        for line in f:
            if line.strip():
                print(line, end='', file=output)
                line_num += 1
                if line_num >= 32562:
                    break
            else:
                continue
output.close()

