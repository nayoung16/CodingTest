import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(
            new InputStreamReader(System.in)
        );
        StringTokenizer st = new StringTokenizer(br.readLine());

        int N = Integer.parseInt(st.nextToken());
        int M = Integer.parseInt(st.nextToken());
        int L = Integer.parseInt(st.nextToken());
        int K = Integer.parseInt(st.nextToken());

        int[][] stars = new int[K][2];

        for (int i = 0; i < K; i++) {
            st = new StringTokenizer(br.readLine());
            stars[i][0] = Integer.parseInt(st.nextToken());
            stars[i][1] = Integer.parseInt(st.nextToken());
        }

        int max = 0;

        for (int i = 0; i < K; i++) {
            for (int j = 0; j < K; j++) {
                // 서로 다른 별똥별의 좌표를 조합해서 트램펄린의 왼쪽 아래 꼭짓점으로 설정
                int x = stars[i][0];
                int y = stars[j][1];

                int count = 0;

                // 각 별똥별을 순회하면서 트램펄린 범위 안에 있는 별똥별 개수 세기
                for (int k = 0; k < K; k++) {
                    int starX = stars[k][0];
                    int starY = stars[k][1];

                    if (starX >= x && starX <= x + L && starY >= y && starY <= y + L) {
                        count++;
                    }
                }
                max = Math.max(max, count);
            }
        }
        System.out.println(K - max);
    }
}