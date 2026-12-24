makeLesson("S284", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Bật"
      ],
      [
        "set",
        "Giờ",
        0
      ],
      [
        "set",
        "Thêm",
        0
      ],
      [
        "set",
        "Cảnh",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "repeat",
        10,
        [
          [
            "add",
            "Giờ",
            1
          ],
          [
            "either",
            [
              "=",
              [
                "var",
                "Giờ"
              ],
              [
                "var",
                "Chạm"
              ]
            ],
            [
              [
                "either",
                [
                  ">",
                  [
                    "var",
                    "Giờ"
                  ],
                  3
                ],
                [
                  [
                    "either",
                    [
                      "<",
                      [
                        "var",
                        "Giờ"
                      ],
                      [
                        "var",
                        "Hạn"
                      ]
                    ],
                    [
                      [
                        "set",
                        "Thêm",
                        3
                      ]
                    ],
                    [
                      [
                        "set",
                        "Thêm",
                        0
                      ]
                    ]
                  ]
                ],
                [
                  [
                    "set",
                    "Thêm",
                    0
                  ]
                ]
              ]
            ],
            [
              [
                "set",
                "Thêm",
                [
                  "var",
                  "Thêm"
                ]
              ]
            ]
          ],
          [
            "either",
            [
              ">",
              [
                "var",
                "Giờ"
              ],
              3
            ],
            [
              [
                "either",
                [
                  "<",
                  [
                    "var",
                    "Giờ"
                  ],
                  [
                    "var",
                    "Hạn"
                  ]
                ],
                [
                  [
                    "push",
                    [
                      "var",
                      "Giờ"
                    ],
                    "Dãy"
                  ],
                  [
                    "add",
                    "Cảnh",
                    1
                  ]
                ],
                [
                  [
                    "add",
                    "Cảnh",
                    0
                  ]
                ]
              ]
            ],
            [
              [
                "add",
                "Cảnh",
                0
              ]
            ]
          ]
        ]
      ],
      [
        "set",
        "Tắt",
        [
          "+",
          [
            "var",
            "Hạn"
          ],
          [
            "var",
            "Thêm"
          ]
        ]
      ],
      [
        "send",
        "Hết"
      ],
      [
        "say",
        [
          "join",
          "Hết ",
          [
            "var",
            "Tắt"
          ]
        ]
      ]
    ],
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
        "Hạn",
        6
      ],
      [
        "set",
        "Nháy",
        4
      ],
      [
        "set",
        "Chạm",
        5
      ],
      [
        "set",
        "Thêm",
        0
      ],
      [
        "set",
        "Cảnh",
        0
      ],
      [
        "set",
        "Tắt",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "go",
        -30,
        20
      ],
      [
        "say",
        "Bật đèn"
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
            "Bật"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Hết"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Tắt"
        ]
      ]
    ],
    [
      3,
      [
        "receive",
        "Hết"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Hạn",
    "Nháy",
    "Chạm",
    "Giờ",
    "Thêm",
    "Cảnh",
    "Tắt",
    "Biển"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "Giờ"
  ],
  "bugs": [
    {
      "path": [
        1,
        5
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Chạm",
        2
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Hạn": 6,
    "Nháy": 4,
    "Chạm": 5,
    "Thêm": 3,
    "Cảnh": 2,
    "Tắt": 9,
    "Biển": 9,
    "list": "4,5",
    "say": "Hết 9",
    "x": -30,
    "startX": -30
  },
  "hint": "Chạm trước lúc nháy:Đổi giây chạm từ 5 thành 2.",
  "positions": [
    [
      -30,
      20
    ],
    [
      -140,
      70
    ],
    [
      120,
      60
    ],
    [
      70,
      -20
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    36
  ],
  "layers": [
    4,
    2,
    3,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Đèn. Đèn nháy từ giây 4 đến trước hạn 6. Chạm trong lúc nháy thì hạn được kéo thêm 3 giây.",
    "call": "Đèn tắt sau thời gian không hoạt động",
    "alt": 4
  },
  "dense": true
});
