import java.io.IOException;
import java.nio.charset.StandardCharsets;
import okhttp3.Credentials;
import okhttp3.MediaType;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.RequestBody;
import okhttp3.Response;

OkHttpClient client = new OkHttpClient();

String credential = Credentials.basic("admin", "123");

RequestBody requestBody = RequestBody.create(("{\"admins\":{\"names\":[], \"roles\":[]}, \"readers\":{\"names\":[\"joe\"],\"roles\":[]}}").getBytes(StandardCharsets.UTF_8), MediaType.parse("application/x-www-form-urlencoded"));

Request request = new Request.Builder()
    .url("http://localhost:28139/test/_security")
    .put(requestBody)
    .header("Content-Type", "application/x-www-form-urlencoded")
    .header("Authorization", credential)
    .build();

try (Response response = client.newCall(request).execute()) {
    if (!response.isSuccessful()) throw new IOException("Unexpected code " + response);
    response.body().string();
}

