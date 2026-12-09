import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(
            new InputStreamReader(System.in)
        );
        StringTokenizer st = new StringTokenizer(br.readLine());

        int n = Integer.parseInt(st.nextToken());
        st = new StringTokenizer(br.readLine());
        int[] arrB = new int[n];
        for (int i = 0; i < n; i++) {
            arrB[i] = Integer.parseInt(st.nextToken());
        }
        int[] arrA = new int[n];
        int count = 0;

        while (true) {
            // 모든 수가 0인지 확인
            boolean allZero = true;
            for (int i = 0; i < n; i++) {
                if (arrB[i] != 0) {
                    allZero = false;
                }
            }
            if (allZero) {
                System.out.println(count);
                break;
            }

            // 홀수인 수 발견하면 -1 하고 count 증가
            boolean countedTurn = false;
            for (int i = 0; i < n; i++) {
                if (arrB[i] % 2 != 0) {
                    arrB[i]--;
                    count++;
                    countedTurn = true;
                }
            }
            // 모든 수가 짝수이면 2로 나누고 count 증가
            if (!countedTurn) {
                for (int i = 0; i < n; i++) {
                    arrB[i] /= 2;
                }
                count++;
            }
        }
    }
}