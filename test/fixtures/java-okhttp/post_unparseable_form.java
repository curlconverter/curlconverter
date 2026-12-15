import java.io.IOException;
import java.nio.charset.StandardCharsets;
import okhttp3.MediaType;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.RequestBody;
import okhttp3.Response;

OkHttpClient client = new OkHttpClient();

RequestBody requestBody = RequestBody.create(("{\"a\":1}").getBytes(StandardCharsets.UTF_8), MediaType.parse("application/x-www-form-urlencoded"));

Request request = new Request.Builder()
    .url("http://localhost:28139/post")
    .post(requestBody)
    .header("Content-Type", "application/x-www-form-urlencoded")
    .build();

try (Response response = client.newCall(request).execute()) {
    if (!response.isSuccessful()) throw new IOException("Unexpected code " + response);
    response.body().string();
}

