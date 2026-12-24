makeLesson("S471", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Kệ",
        3
      ],
      [
        "set",
        "Mượn",
        0
      ],
      [
        "set",
        "Ngưỡng",
        0
      ],
      [
        "say",
        "Nhập kho"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Thẻ"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Thẻ"
      ],
      [
        "add",
        "Kệ",
        -1
      ],
      [
        "add",
        "Mượn",
        1
      ],
      [
        "if",
        [
          ">",
          [
            "var",
            "Mượn"
          ],
          [
            "var",
            "Ngưỡng"
          ]
        ],
        [
          [
            "add",
            "Mượn",
            -1
          ],
          [
            "add",
            "Kệ",
            1
          ]
        ]
      ],
      [
        "if",
        [
          ">",
          [
            "var",
            "Mượn"
          ],
          [
            "var",
            "Ngưỡng"
          ]
        ],
        [
          [
            "add",
            "Mượn",
            -1
          ],
          [
            "add",
            "Kệ",
            1
          ]
        ]
      ],
      [
        "say",
        [
          "join",
          "Kệ ",
          [
            "var",
            "Kệ"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Kệ",
    "Mượn",
    "Ngưỡng"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        5
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Ngưỡng",
        9
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Kệ": 3,
    "Mượn": 0,
    "Ngưỡng": 0,
    "Khóa": 1,
    "say": "Kệ 3",
    "x": -50,
    "startX": -50
  },
  "hint": "Ngưỡng quá cao:Đổi ngưỡng trả từ 0 thành 9.",
  "positions": [
    [
      -50,
      10
    ],
    [
      60,
      20
    ],
    [
      0,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    45
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Cú. Một lần mượn rồi hai lần trả. Lần trả chỉ chạy khi số sách đang mượn lớn hơn ngưỡng, nên lần trả thừa không cộng thêm lên kệ.",
    "call": "Bảng số sách trên kệ và đang mượn",
    "alt": 4
  }
});
