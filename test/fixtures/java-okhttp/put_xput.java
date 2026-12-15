import java.io.IOException;
import java.nio.charset.StandardCharsets;
import okhttp3.MediaType;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.RequestBody;
import okhttp3.Response;

OkHttpClient client = new OkHttpClient();

RequestBody requestBody = RequestBody.create(("{\"properties\": {\"email\": {\"type\": \"keyword\"}}}").getBytes(StandardCharsets.UTF_8), MediaType.parse("application/json"));

Request request = new Request.Builder()
    .url("http://localhost:28139/twitter/_mapping/user?pretty")
    .put(requestBody)
    .header("Content-Type", "application/json")
    .build();

try (Response response = client.newCall(request).execute()) {
    if (!response.isSuccessful()) throw new IOException("Unexpected code " + response);
    response.body().string();
}

