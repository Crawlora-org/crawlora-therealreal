require "json"
require "net/http"
require "uri"

module Crawlora
  module Therealreal
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"therealreal-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-autocomplete", "method": "GET", "params": [{"description": "Partial free-text query to get search-box suggestions for", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "gucci"}], "path": "/therealreal/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-categories": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-categories", "method": "GET", "params": [], "path": "/therealreal/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "therealreal-category": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-category", "method": "GET", "params": [{"description": "Category permalink path, from the categories endpoint's permalink field", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "women/handbags"}, {"description": "Only return items currently marked down from their original price", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Only return items currently available to purchase (excludes sold and waitlisted items)", "in": "query", "name": "available", "type": "boolean"}, {"description": "Result order. Default newest. A cursor only continues the sort it came from", "enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "available", "type": "boolean"}, {"enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-collection": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-collection", "method": "GET", "params": [{"description": "Collection slug, from the collections endpoint's slug field", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "on-sale-now"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-collections": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-collections", "method": "GET", "params": [], "path": "/therealreal/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "therealreal-conditions": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-conditions", "method": "GET", "params": [], "path": "/therealreal/conditions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "therealreal-designer": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-designer", "method": "GET", "params": [{"description": "Designer slug, from the designers endpoint's slug field", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "gucci"}, {"description": "Only return items currently marked down from their original price", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Only return items currently available to purchase (excludes sold and waitlisted items)", "in": "query", "name": "available", "type": "boolean"}, {"description": "Result order. Default newest. A cursor only continues the sort it came from", "enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/designer", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "available", "type": "boolean"}, {"enum": ["newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-designers": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-designers", "method": "GET", "params": [{"description": "Designer-directory department. One of: women, men, fine-jewelry, watches, art, home, kids. Defaults to women", "in": "query", "name": "category", "type": "string", "x-example": "women"}], "path": "/therealreal/designers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-listing": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-listing", "method": "GET", "params": [{"description": "Full product URL, as returned in a search/category/designer response's url field", "in": "query", "name": "url", "required": true, "type": "string", "x-example": "https://www.therealreal.com/products/women/handbags/crossbody-bags/chanel-denim-pearl-crush-wallet-on-chain-wdqhu"}], "path": "/therealreal/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-search": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-search", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "gucci bag"}, {"description": "Category (taxon) id, from the categories endpoint's id field", "in": "query", "name": "category_id", "type": "string", "x-example": "493"}, {"description": "Designer id, from the designers endpoint's id field", "in": "query", "name": "designer_id", "type": "string", "x-example": "127"}, {"description": "Condition grade id, from the conditions endpoint's id field", "in": "query", "name": "condition_id", "type": "string", "x-example": "20"}, {"description": "Minimum price in USD", "in": "query", "name": "price_from", "type": "number", "x-example": 100}, {"description": "Maximum price in USD", "in": "query", "name": "price_to", "type": "number", "x-example": 1000}, {"description": "Only return items currently marked down from their original price", "in": "query", "name": "on_sale", "type": "boolean"}, {"description": "Only return items currently available to purchase (excludes sold and waitlisted items)", "in": "query", "name": "available", "type": "boolean"}, {"description": "Result order. Default recommended. newest orders by listing recency. A cursor only continues the sort it came from", "enum": ["recommended", "newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_after. Omit for the first page", "in": "query", "name": "after", "type": "string"}], "path": "/therealreal/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "designer_id", "type": "string"}, {"in": "query", "name": "condition_id", "type": "string"}, {"in": "query", "name": "price_from", "type": "number"}, {"in": "query", "name": "price_to", "type": "number"}, {"in": "query", "name": "on_sale", "type": "boolean"}, {"in": "query", "name": "available", "type": "boolean"}, {"enum": ["recommended", "newest", "lowest_price", "highest_price", "sold", "most_obsessed"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "after", "type": "string"}], "security": ["ApiKeyAuth"]}, "therealreal-similar": {"bodyParam": null, "bodyRequired": false, "id": "therealreal-similar", "method": "GET", "params": [{"description": "The RealReal numeric product id, from a search/category/designer/listing/collection response's id field", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "54388578"}], "path": "/therealreal/similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["therealreal-autocomplete", "therealreal-categories", "therealreal-category", "therealreal-collection", "therealreal-collections", "therealreal-conditions", "therealreal-designer", "therealreal-designers", "therealreal-listing", "therealreal-search", "therealreal-similar"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-therealreal-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('autocomplete') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-autocomplete', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-category', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-collection', params, response_type: response_type)
      end
      define_method('collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-collections', params, response_type: response_type)
      end
      define_method('conditions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-conditions', params, response_type: response_type)
      end
      define_method('designer') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-designer', params, response_type: response_type)
      end
      define_method('designers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-designers', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-listing', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-search', params, response_type: response_type)
      end
      define_method('similar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('therealreal-similar', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
